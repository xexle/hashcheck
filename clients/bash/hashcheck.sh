#!/usr/bin/env bash
# Source this file to use the functions directly.

hashcheck_source() {
    case "$1" in
        0) printf '%s\n' not_found ;;
        1) printf '%s\n' service_listed ;;
        2) printf '%s\n' validator_submitted ;;
        3) printf '%s\n' user_reported ;;
        *) return 1 ;;
    esac
}

hashcheck_sha256() {
    local digest
    if [[ ! -f "$1" || -L "$1" ]]; then
        printf 'Expected a regular file: %s\n' "$1" >&2
        return 1
    fi
    digest=$(openssl dgst -sha256 -r < "$1") || return 1
    printf '%s\n' "${digest%% *}"
}

hashcheck_hashes() { _hashcheck_run hash "$@"; }
hashcheck_file() { _hashcheck_run file "$@"; }
hashcheck_dir() { _hashcheck_run dir "$@"; }

_hashcheck_run() (
    set -o pipefail
    local LC_ALL=C
    local mode=${1:-} path hash batch status work
    local url='https://hashcheck.xexle.com/api/check'
    if [[ ${BASH_SOURCE[0]} == "$0" && ${HASHCHECK_TEST_PORT+x} ]]; then
        if [[ ! $HASHCHECK_TEST_PORT =~ ^[1-9][0-9]{0,4}$ ]] || (( HASHCHECK_TEST_PORT > 65535 )); then
            printf 'Invalid HASHCHECK_TEST_PORT\n' >&2
            return 1
        fi
        url="http://127.0.0.1:$HASHCHECK_TEST_PORT/api/check"
    fi
    if (( $# < 2 )) || [[ $mode != hash && ( $# != 2 || ( $mode != file && $mode != dir ) ) ]]; then
        printf 'Usage: hashcheck.sh hash HASH [HASH ...] | file PATH | dir PATH\n' >&2
        return 1
    fi
    shift
    work=$(mktemp -d "${TMPDIR:-/tmp}/hashcheck.XXXXXXXX") || return 1
    trap 'rm -rf -- "$work"' EXIT

    if [[ $mode == hash ]]; then
        for hash in "$@"; do
            if [[ ! $hash =~ ^[a-fA-F0-9]{64}$ ]]; then
                printf 'Invalid SHA-256 digest\n' >&2
                return 1
            fi
        done
        printf '%s\n' "$@" | tr 'A-F' 'a-f' > "$work/hashes" || return 1
    else
        if [[ $mode == file ]]; then
            printf '%s\0' "$1" > "$work/files" || return 1
        else
            path=$1
            while [[ $path == */ && $path != / ]]; do path=${path%/}; done
            if [[ ! -d $path || -L $path ]]; then
                printf 'Expected a directory: %s\n' "$path" >&2
                return 1
            fi
            [[ $path == -* ]] && path="./$path"
            find "$path" -type f -print0 > "$work/files" || return 1
        fi
        # Keep path names out of HTTP requests and preserve embedded newlines.
        while IFS= read -r -d '' path; do
            hash=$(hashcheck_sha256 "$path") || return 1
            printf '%s\n' "$hash" >> "$work/hashes" || return 1
            printf '%s\0%s\0' "$path" "$hash" >> "$work/map" || return 1
        done < "$work/files"
        if [[ ! -s $work/files ]]; then
            printf '{}\n'
            return 0
        fi
    fi

    awk '!seen[$0]++ {printf "%s%s", n % 100 ? "," : (n ? "\n" : ""), $0; n++}
         END {print ""}' "$work/hashes" > "$work/batches" || return 1
    while IFS= read -r batch; do
        if [[ -s $work/results ]]; then sleep 10 || return 1; fi
        status=$(curl --disable --silent --show-error --max-time 30 --max-filesize 1048576 \
            --noproxy 127.0.0.1 --data-urlencode "hashes=$batch" --data 'include_missing=1' \
            --output "$work/reply" --write-out '%{http_code}' "$url") || return 1
        if [[ $status != 2?? ]]; then
            printf 'HashCheck HTTP %s\n' "$status" >&2
            return 1
        fi
        jq -ecs --arg batch "$batch" '
            if length != 1 then error("Invalid HashCheck response") else .[0] end |
            if .message != null and .message != "" then error("HashCheck: " + (.message|tostring))
            elif .status != true or (.data|type) != "object"
                or (.data|keys) != ($batch|split(",")|sort)
                or (all(.data[]; . == 0 or . == 1 or . == 2 or . == 3)|not)
            then error("Incomplete or rejected HashCheck request")
            else .data end
        ' "$work/reply" >> "$work/results" || return 1
    done < "$work/batches"

    if [[ $mode == hash ]]; then
        jq -cs 'add' "$work/results"
    else
        jq -cs --rawfile map "$work/map" '
            add as $codes | ($map | split("\u0000")) as $pairs |
            reduce range(0; ($pairs|length) - 1; 2) as $i
                ({}; .[$pairs[$i]] = $codes[$pairs[$i+1]])
        ' "$work/results"
    fi
)

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
    _hashcheck_run "$@"
fi
