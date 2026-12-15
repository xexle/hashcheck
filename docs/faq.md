# Frequently asked questions

**English** · [简体中文](zh-CN/faq.md) · [Español](es/faq.md) · [Português](pt-BR/faq.md) · [Deutsch](de/faq.md) · [Français](fr/faq.md) · [Русский](ru/faq.md) · [한국어](ko/faq.md)

[Home](../README.md) · [Service FAQ](https://hashcheck.xexle.com/faq)

## Do I need a key or a paid account?

Public lookup is free and needs no API key. [Automated additions](validators.md) require prior approval.

## Can I use a filename, MD5 or a perceptual hash?

Use the SHA-256 of the file bytes. Renaming a file does not change its digest. HashCheck performs exact lookups and cannot determine similarity.

## Why is the response empty?

Default lookup returns matches only. Check `status` and `message` first. Request `include_missing=1` for explicit results and compare the returned keys with your input. See [API errors](api.md).

## Does a match justify blocking a user?

A match identifies a record. Review the source, context and the rules of your platform. User reports are unverified. An absent record does not establish that a file is safe.

## Can I test without contacting HashCheck?

Yes. [Run the contract tests](../CONTRIBUTING.md) with a local server and synthetic inputs. Normal CLI commands use the hosted service.

## Where should I report an incorrect record?

Use [Xexle support](https://xexle.com/contact). Avoid posting hashes, tokens or case details in public issues.
