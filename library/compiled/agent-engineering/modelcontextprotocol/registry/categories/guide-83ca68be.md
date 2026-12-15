# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Gateway Fabric operations

res-f75df34bd5615c651e4d · 31 files · extracted · source excerpt

deploy/gateway-canary/README.md

Staging and production use OSS Gateway Fabric with no running ingress-nginx or duplicate canary. See \[production completion\](production-completion.md) for final checks, \[compact staging\](compact-staging.md) for the everyday two-node topology, and \[production recovery\](production-migration.md#rollback) for Git-based…

## Local read-path benchmark

res-1147cfed3ff463e418a6 · 19 files · extracted · source excerpt

tools/readbench/README.md

This harness measures the real registry HTTP routes with PostgreSQL 17 and an isolated synthetic dataset. It does not contact production or staging, and does not provision cloud resources. Every database and HTTP target must use a literal loopback IP; the database must be named \`registry\_bench\`. The development…

## MCP Publisher Tool - Development

res-0da1539513b542ba3a4a · 40 files · extracted · source excerpt

cmd/publisher/README.md

CLI tool for publishing MCP servers to the registry.

## MCP Registry

res-b335630551682c19a781 · 1 file · described · enrichment

README.md

Source of the official MCP Registry, an app-store-style Go service that lists MCP servers for clients; its API entered a v0.1 freeze in October 2025.

## MCP Registry Documentation

res-0b5ca119d2be595aa307 · 3 files · extracted · source excerpt

docs/README.md

The MCP registry provides MCP clients with a list of MCP servers, like an app store for MCP servers.

## MCP Registry Kubernetes Deployment

res-0db16276644fc4f21eae · 1 file · described · enrichment

deploy/README.md

Pulumi code that deploys the MCP Registry to Kubernetes, either locally with an existing kubeconfig such as minikube or on Google Cloud.

## Mirror Production Data

res-9a76db5cb7e9ed7844e3 · 4 files · extracted · source excerpt

scripts/mirror\_data/README.md

Tools to fetch and load production registry data for local testing and migration debugging.

## Public-ingress staging benchmark

res-40122f72edf61773738f · 106 files · extracted · source excerpt

tools/ingressbench/README.md

The \[production workload audit\](WORKLOAD\_PROFILE.md) found that the earlier stress workload does not reproduce the observed production cycle closely enough to serve as its acceptance test. Read that qualification before choosing rates or interpreting capacity results.

## Reference Documentation

res-72db60f9730e86ffd042 · 3 files · extracted · source excerpt

docs/reference/README.md

Technical specifications and quick lookups for the MCP Registry.

## Schema Files

res-3b32687053d36067b257 · 7 files · extracted · source excerpt

internal/validators/schemas/README.md

This directory contains JSON Schema files that are embedded into the Go binary (using the \`go:embed\` directive) for runtime validation.

## usage-collector

res-3585b3deaf3f1828fc70 · 2 files · extracted · source excerpt

cmd/usage-collector/README.md

Records how the hosted registry was used on each full UTC day, and what was published to it.

