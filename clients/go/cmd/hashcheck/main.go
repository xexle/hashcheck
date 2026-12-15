package main

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"strconv"

	"xexle/hashcheck"
)

func run(args []string) (map[string]hashcheck.Code, error) {
	client := hashcheck.Client{}
	if raw, ok := os.LookupEnv("HASHCHECK_TEST_PORT"); ok {
		n, err := strconv.ParseUint(raw, 10, 16)
		if err != nil || n == 0 {
			return nil, errors.New("invalid HASHCHECK_TEST_PORT")
		}
		client.TestPort = uint16(n)
	}
	switch {
	case len(args) >= 2 && args[0] == "hash":
		return client.CheckHashes(args[1:])
	case len(args) == 2 && args[0] == "file":
		code, err := client.CheckFile(args[1])
		if err != nil {
			return nil, err
		}
		return map[string]hashcheck.Code{args[1]: code}, nil
	case len(args) == 2 && args[0] == "dir":
		return client.CheckDirectory(args[1])
	default:
		return nil, errors.New("usage: hashcheck hash HASH [HASH ...] | file PATH | dir PATH")
	}
}

func main() {
	result, err := run(os.Args[1:])
	if err == nil {
		err = json.NewEncoder(os.Stdout).Encode(result)
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
}
