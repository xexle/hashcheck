// Package hashcheck checks SHA-256 digests with Xexle HashCheck.
package hashcheck

import (
	"bytes"
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"io/fs"
	"net/http"
	"net/url"
	"os"
	"path/filepath"
	"strings"
	"time"
)

type Code int

const (
	NotFound Code = iota
	ServiceListed
	ValidatorSubmitted
	UserReported
)

// Source describes the origin of a record, not a verdict about the file.
func (code Code) Source() string {
	switch code {
	case NotFound:
		return "not_found"
	case ServiceListed:
		return "service_listed"
	case ValidatorSubmitted:
		return "validator_submitted"
	case UserReported:
		return "user_reported"
	}
	return "unknown"
}

// Client uses the public service by default. Only set TestPort to run
// against a mock server on the loopback interface.
type Client struct {
	TestPort uint16
}

func (c Client) endpoint() string {
	if c.TestPort != 0 {
		return fmt.Sprintf("http://127.0.0.1:%d/api/check", c.TestPort)
	}
	return "https://hashcheck.xexle.com/api/check"
}

var httpClient = &http.Client{
	Timeout: 30 * time.Second,
	CheckRedirect: func(*http.Request, []*http.Request) error {
		return http.ErrUseLastResponse
	},
}

func lookup(api string, hashes []string, result map[string]Code) error {
	resp, err := httpClient.PostForm(api, url.Values{
		"hashes":          {strings.Join(hashes, ",")},
		"include_missing": {"1"},
	})
	if err != nil {
		return err
	}
	defer resp.Body.Close()
	if resp.StatusCode < 200 || resp.StatusCode >= 300 {
		return fmt.Errorf("HashCheck HTTP %d", resp.StatusCode)
	}
	const limit = 1 << 20
	body, err := io.ReadAll(io.LimitReader(resp.Body, limit+1))
	if err != nil {
		return err
	}
	var reply struct {
		Status  bool                       `json:"status"`
		Message string                     `json:"message"`
		Data    map[string]json.RawMessage `json:"data"`
	}
	if len(body) > limit || json.Unmarshal(body, &reply) != nil {
		return errors.New("invalid HashCheck response")
	}
	if reply.Message != "" {
		return fmt.Errorf("HashCheck: %s", reply.Message)
	}
	if !reply.Status || len(reply.Data) != len(hashes) {
		return errors.New("incomplete or rejected HashCheck request")
	}
	for _, hash := range hashes {
		code := bytes.TrimSpace(reply.Data[hash])
		if len(code) != 1 || code[0] < '0' || code[0] > '3' {
			return errors.New("missing or invalid HashCheck code")
		}
		result[hash] = Code(code[0] - '0')
	}
	return nil
}

// CheckHashes validates and deduplicates the entire input before sending it.
// Requests in a single operation are spaced at least ten seconds apart.
func (c Client) CheckHashes(hashes []string) (map[string]Code, error) {
	if len(hashes) == 0 {
		return nil, errors.New("expected at least one SHA-256 digest")
	}
	unique := make([]string, 0, len(hashes))
	seen := make(map[string]bool)
	for _, hash := range hashes {
		if len(hash) != 64 {
			return nil, errors.New("invalid SHA-256 digest")
		}
		if _, err := hex.DecodeString(hash); err != nil {
			return nil, errors.New("invalid SHA-256 digest")
		}
		hash = strings.ToLower(hash)
		if !seen[hash] {
			unique = append(unique, hash)
			seen[hash] = true
		}
	}
	api := c.endpoint()
	result := make(map[string]Code, len(unique))
	for i := 0; i < len(unique); i += 100 {
		if i > 0 {
			time.Sleep(10 * time.Second)
		}
		if err := lookup(api, unique[i:min(i+100, len(unique))], result); err != nil {
			return nil, err
		}
	}
	return result, nil
}

// HashFile streams a regular file into a local SHA-256 digest.
func HashFile(path string) (string, error) {
	info, err := os.Lstat(path)
	if err != nil {
		return "", err
	}
	if !info.Mode().IsRegular() {
		return "", fmt.Errorf("expected a regular file: %s", path)
	}
	f, err := os.Open(path)
	if err != nil {
		return "", err
	}
	defer f.Close()
	digest := sha256.New()
	if _, err := io.Copy(digest, f); err != nil {
		return "", err
	}
	return hex.EncodeToString(digest.Sum(nil)), nil
}

// CheckFile computes the local digest of one file and checks it.
func (c Client) CheckFile(path string) (Code, error) {
	hash, err := HashFile(path)
	if err != nil {
		return -1, err
	}
	result, err := c.CheckHashes([]string{hash})
	if err != nil {
		return -1, err
	}
	return result[hash], nil
}

// CheckDirectory skips links and non-regular entries. Only digests leave the device.
func (c Client) CheckDirectory(root string) (map[string]Code, error) {
	files := make(map[string]string)
	hashes := []string{}
	err := filepath.WalkDir(root, func(path string, entry fs.DirEntry, err error) error {
		if err != nil {
			return err
		}
		if path == root && !entry.IsDir() {
			return fmt.Errorf("expected a directory: %s", path)
		}
		if entry.Type().IsRegular() {
			digest, err := HashFile(path)
			if err != nil {
				return err
			}
			files[path] = digest
			hashes = append(hashes, digest)
		}
		return nil
	})
	if err != nil {
		return nil, err
	}
	result := make(map[string]Code, len(files))
	if len(files) == 0 {
		return result, nil
	}
	codes, err := c.CheckHashes(hashes)
	if err != nil {
		return nil, err
	}
	for path, digest := range files {
		result[path] = codes[digest]
	}
	return result, nil
}
