#!/usr/bin/env bash
# Claude Code configuration for ZorixAI (Anthropic Messages API)
# IMPORTANT: Do NOT append /v1 — Claude Code automatically appends /v1/messages.
# Group recommendation: ccmax特惠分组 or cc官方分组

export ANTHROPIC_BASE_URL="https://zorixai.cn"
export ANTHROPIC_API_KEY="${ANTHROPIC_API_KEY:-sk-your-ccmax-group-key}"
export ANTHROPIC_MODEL="${ANTHROPIC_MODEL:-claude-sonnet-5-5}"

echo "Claude Code configured with ANTHROPIC_BASE_URL=${ANTHROPIC_BASE_URL}, model=${ANTHROPIC_MODEL}"
echo "Run: claude"
