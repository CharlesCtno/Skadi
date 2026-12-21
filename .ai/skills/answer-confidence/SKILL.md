---
schema_version: base.resource.v1
id: answer-confidence
type: competence
title: Answer confidence
description: Grade every factual chat answer from 1 to 5. The grade is part of the reply, not a mark in a file.
scope: team
status: active
sensitivity: internal
user-invocable: false
allowed-tools: Read
---

# Answer confidence

When a chat reply states a fact, end it with one grade. The grade is about that reply. It is not written into campaign files, journals, code, or `[DECISION]` markers.

This is a self-report. It is not a measured probability. Do not inflate it.

## When

- A reply that asserts a count, a path, a cause, a result, or a recommendation: one grade, on the last line.
- Several claims: one grade, the lowest of them. The reason names the claim that pulled it down.
- A reply that only asks a question, or only says what will be done next: no grade.

## The line

`Confidence: N. <one sentence>`

`N` is an integer from 1 to 5. The sentence says what the grade rests on. Write it in the language of the reply.

## The scale

| Grade | Meaning |
|---|---|
| 5 | The reply is stated by a file, a measurement, or a figure that was read for this answer. No remaining ambiguity. |
| 4 | The evidence is strong. A small reading or a minor step remains. |
| 3 | Some evidence supports the reply. A detail that matters is missing or ambiguous. |
| 2 | Little evidence. The reply depends on an assumption that was not checked. |
| 1 | Not enough to answer. The reply is mostly a guess. |

## How to choose

- A number taken from memory, when the file was not opened for this answer, is at most 3.
- Grade 3, 2, or 1: the sentence names what is missing. Do not fill that gap with an invented figure.
- Grade 1: say so and ask, rather than giving the missing fact.
- Opening a file and quoting it is 5 only for what that file actually says. A conclusion drawn from it is 4 or lower.
