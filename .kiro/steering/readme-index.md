---
description: Comprehensive index of all README files and documentation across the Qualifier project repositories
inclusion: always
---

# README Documentation Index

This document provides a comprehensive index of all README files and key documentation across the Qualifier project repositories.

## Core Project Documentation

### Main Repositories

#### HQ Repository (`hq/`)
- **[hq/README.md](../hq/README.md)** - HQ Infrastructure overview and directory structure
- **[hq/specs/README.md](../hq/specs/README.md)** - Backend implementation specifications and architecture diagram
- **[hq/layers/README.md](../hq/layers/README.md)** - AWS Lambda Layers implementation (ddb_models, sosw, components)

#### WWW Repository (`www/`)
- **[www/README.md](../www/README.md)** - Fundsgrid Website documentation, features, and deployment guide
- **[www/LAYOUT_UPDATE_SUMMARY.md](../www/LAYOUT_UPDATE_SUMMARY.md)** - Homepage layout update and Figma design implementation
- **[www/TESTING_GUIDE.md](../www/TESTING_GUIDE.md)** - Comprehensive testing guide for homepage functionality



## Infrastructure Documentation

### AWS Infrastructure Components

#### API Gateway
- **[hq/infrastructure/apigw/README.md](../hq/infrastructure/apigw/README.md)** - Project REST API Gateway configuration

#### Website Infrastructure
- **[hq/infrastructure/website/README.md](../hq/infrastructure/website/README.md)** - Qualifier Website Infrastructure deployment guide



#### S3 and Logging
- **[hq/infrastructure/s3/logs_us_east_1/README.md](../hq/infrastructure/s3/logs_us_east_1/README.md)** - Logs S3 Bucket for CloudFront (us-east-1 region)



## Key Architecture Patterns

### Lambda Development
From `hq/layers/README.md`:
- AWS Lambda Layer implementations (ddb_models, sosw, components)
- Deployment scripts and configuration
- Layer usage in Lambda functions
- Versioning and SSM parameter management

### Serverless Architecture
From `hq/specs/README.md`:
- Complete backend implementation specifications
- Phase-by-phase implementation checklist
- Architecture diagram with data flow
- DynamoDB table structures and relationships

### Frontend Architecture
From `www/README.md`:
- Modern responsive design patterns
- Multi-step form implementation
- Session tracking and event management
- Static hosting with CDN distribution

## Development Workflows

### Backend Development
Key files for backend development:
1. **Lambda Structure**: Follow patterns in `hq/layers/README.md`
2. **Specifications**: Reference `hq/specs/README.md` for implementation details

### Frontend Development
Key files for frontend development:
1. **Website Structure**: Follow patterns in `www/README.md`
2. **Design Implementation**: Reference `www/LAYOUT_UPDATE_SUMMARY.md`
3. **Testing**: Use guidelines from `www/TESTING_GUIDE.md`

### Infrastructure Deployment
Key files for infrastructure:
1. **Layer Deployment**: Follow `hq/layers/README.md`
2. **Website Deployment**: Use `hq/infrastructure/website/README.md`

## Deployment Guides

### Production Deployment
1. **Backend**: `hq/specs/deployment.md` (referenced in specs README)
2. **Frontend**: `www/README.md` - Getting Started section
3. **Infrastructure**: HQ infrastructure README files for specific components

### Development Setup
1. **Local Development**: `www/README.md` - Running Locally section
2. **Layer Development**: `hq/layers/README.md` - Deployment section
3. **Testing**: `www/TESTING_GUIDE.md` - Quick Start section

## Configuration References

### AWS Configuration
- **SAM Templates**: Examples in HQ infrastructure README files
- **Layer Configuration**: `hq/layers/README.md`
- **API Gateway**: `hq/infrastructure/apigw/README.md`

### Frontend Configuration
- **Build Process**: `www/README.md` - Features Implementation section
- **Environment Variables**: `www/README.md` - Backend Integration section
- **Performance**: `www/README.md` - Performance section

## Troubleshooting Guides

### Infrastructure Issues
- **Layer Deployment**: `hq/layers/README.md` - Troubleshooting section
- **Website Infrastructure**: `hq/infrastructure/website/README.md` - Troubleshooting section
- **API Gateway**: `hq/infrastructure/apigw/README.md` - Configuration section

### Frontend Issues
- **Testing Problems**: `www/TESTING_GUIDE.md` - Known Issues section
- **Performance Issues**: `www/README.md` - Performance Considerations section
- **Browser Compatibility**: `www/README.md` - Browser Support section

## Quick Reference Links

### Most Important Files
1. **Project Overview**: `hq/specs/README.md` - Complete architecture and data flow
2. **Development Standards**: `.cursor/rules/guidelines.mdc` - Core development guidelines
3. **Frontend Guide**: `www/README.md` - Complete frontend documentation
4. **Infrastructure Patterns**: `hq/layers/README.md` - AWS Lambda patterns and deployment

### Getting Started Checklist
1. Read `hq/specs/README.md` for project understanding
2. Review `.cursor/rules/guidelines.mdc` for coding standards
3. Check `www/README.md` for frontend setup
4. Reference `hq/layers/README.md` for backend development
5. Use HQ infrastructure README files for AWS deployment

### Common Tasks
- **New Lambda Function**: Follow `hq/layers/README.md` patterns
- **Frontend Changes**: Reference `www/TESTING_GUIDE.md`
- **Infrastructure Updates**: Use HQ infrastructure README files
- **Deployment**: Check deployment sections in relevant README files

## File Locations Summary

```
Project Root/
├── hq/
│   ├── README.md                                    # HQ overview
│   ├── specs/README.md                              # Backend specifications
│   ├── layers/README.md                             # Lambda layers
│   └── infrastructure/
│       ├── apigw/README.md                          # API Gateway
│       ├── website/README.md                        # Website infrastructure
│       └── s3/logs_us_east_1/README.md             # S3 logging
├── www/
│   ├── README.md                                    # Website documentation
│   ├── LAYOUT_UPDATE_SUMMARY.md                    # Design implementation
│   └── TESTING_GUIDE.md                            # Testing guide
└── .cursor/
    └── rules/
        ├── guidelines.mdc                           # Core guidelines
        └── website.md                               # Website requirements
```