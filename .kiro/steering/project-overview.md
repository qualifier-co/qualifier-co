---
description: Core project overview and architecture for the Qualifier Lead Generation platform
inclusion: always
---

# Qualifier Project Overview

## Project Description

**Qualifier** is an AI-powered comparison website with deep funnel for Lead Generation in the FinTech area specifically in Business Loans. The project is not acquiring traffic directly from Ad Platforms but from partners via CPC and CPL payment models.

## Architecture Overview

- **Frontend**: Static website with React application in TypeScript served from S3 via CloudFront CDN
- **Backend**: AWS Lambda functions with API Gateway
- **Database**: DynamoDB for events, wizard steps, and conversions
- **File Storage**: S3 for uploaded bank statements
- **Infrastructure**: Serverless-first approach using AWS SAM

## Repository Structure

The codebase is organized into multiple GitHub repositories:

| Repository | Purpose | Description |
|------------|---------|-------------|
| `hq` | Core Infrastructure | Shared codebase including AWS Lambda Layers with ORM models |
| `www` | Web Frontend | Frontend web applications |
| `qualifier-co` | Public Repository | Public-facing project information |

## User Flow

External traffic source (Ads) → Our Landing page → Wizard → Submit each step to our temporary DB → Submit Lead request → [Optional] Upload files with bank statements → [Optional] Connect Plaid → Send to destination API (Salesforce or similar) → Delete from our DB PII and keep only the tracking information

## Website Structure

- Landing pages (`index.html` and any other custom pages)
- Wizard pages (`wizard.html`) - Multi-step form
- Status pages (processing, success)
- Static pages (about us, contact, terms, privacy)

## Technology Stack

- **Cloud Platform**: AWS (Amazon Web Services)
- **Architecture**: Serverless-first approach
- **Core Services**: AWS Lambda, API Gateway, DynamoDB, S3
- **Infrastructure as Code**: AWS SAM (Serverless Application Model)
- **Primary Language**: Python 3.13
- **Frontend**: HTML, CSS, vanilla JavaScript (no frameworks)

## Data Flow

1. **Page Load**: Frontend generates UUID4 session_id, stores in Session Storage
2. **Page Visit**: Frontend sends PageVisit event to `/events` endpoint
3. **Step Navigation**: On each "Next" click, frontend sends step data to `/wizard/step`
   - Every save creates a NEW record (schema: `session_id` + `created_at`)
   - Full audit trail preserved - user can edit steps multiple times
4. **File Upload**: Files uploaded via `/wizard/upload`, stored in S3
5. **Final Submit**: Frontend calls `/wizard/submit` triggering:
   - Query all records for session_id from `wizard_steps` table
   - Deduplicate: Get latest record per step_number (by `created_at`)
   - Combine latest step data into application
   - Save complete lead to `conversions` table
   - Async invoke Salesforce pusher (if files exist)
   - Async invoke Boberdoo pusher

## Session Tracking

- Unique session-id generated on the front-end (UUID4) during first event
- Session-id saved in Local Storage and passed with all tracking/lead events
- Events saved directly to DDB via API GW -> DDB integration
- Form submission saved to separate DDB table `conversions` before sending to destination API

## Key Components

### Frontend (www/)
- Modern, responsive design optimized for conversions
- Multi-step wizard interface for loan applications
- Session tracking and event management
- Mobile-first approach with touch-friendly interactions

### Backend (hq/)
- AWS Lambda functions for all business logic
- DynamoDB tables for events, wizard steps, conversions
- S3 bucket for file uploads (bank statements)
- API Gateway for REST endpoints
- AWS Secrets Manager for API credentials

### Infrastructure
- CloudFront CDN for global content delivery
- Route53 for DNS management
- ACM certificates for SSL/TLS
- AWS SAM templates for infrastructure as code