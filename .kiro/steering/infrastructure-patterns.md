---
description: Infrastructure patterns and AWS SAM template guidelines for the Qualifier project
inclusion: always
---

# Infrastructure Patterns

## AWS SAM Template Standards

### Template Structure

All SAM templates should follow this consistent structure:

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Description: [Brief description of the stack]

Parameters:
  Stage:
    Type: String
    Default: dev
    AllowedValues: [dev, staging, prod]
    Description: Deployment stage

Conditions:
  IsProd: !Equals [!Ref Stage, prod]

Globals:
  Function:
    Runtime: python3.13
    Timeout: 30
    MemorySize: 128
    Environment:
      Variables:
        STAGE: !Ref Stage

Resources:
  # Resources here

Outputs:
  # Outputs here
```

### Naming Conventions

#### Resource Naming
- **All Environments**: Use consistent resource names without stage prefixes
- Since dev and prod are in separate AWS accounts, no need for stage prefixes to avoid naming conflicts
- Examples: `chapter-requests`, `events-table`, `uploads-bucket`

#### Stack Naming
- Format: `{service-type}-{resource-name}`
- Examples: `hq-sqs-chapter-requests`, `hq-ddb-events`, `hq-lambda-save-event`

### Parameters and Conditions

#### Standard Parameters
```yaml
Parameters:
  Stage:
    Type: String
    Default: dev
    AllowedValues: [dev, staging, prod]
    Description: Deployment stage
```

#### Standard Conditions
```yaml
Conditions:
  IsProd: !Equals [!Ref Stage, prod]
  IsStaging: !Equals [!Ref Stage, staging]
  IsDev: !Equals [!Ref Stage, dev]
```

## Lambda Function Patterns

### Standard Lambda Configuration

```yaml
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: src/
      Handler: app.lambda_handler
      Runtime: python3.13
      Timeout: 30
      MemorySize: 128
      Environment:
        Variables:
          STAGE: !Ref Stage
          TABLE_NAME: !Ref MyTable
      Layers:
        - !Ref {{resolve:ssm:lambda-layer-ddb-models-latest}}
        - !Ref {{resolve:ssm:lambda-layer-sosw-latest}}
      Policies:
        - DynamoDBCrudPolicy:
            TableName: !Ref MyTable
      Events:
        ApiEvent:
          Type: Api
          Properties:
            Path: /my-endpoint
            Method: post
```

### Required Lambda Layers

All Lambda functions should include these layers:

```yaml
Layers:
  - !Ref {{resolve:ssm:lambda-layer-ddb-models-latest}}
  - !Ref {{resolve:ssm:lambda-layer-sosw-latest}}
```

## DynamoDB Patterns

### Standard Table Configuration

```yaml
Resources:
  MyTable:
    Type: AWS::DynamoDB::Table
    Properties:
      TableName: my-table
      BillingMode: ON_DEMAND
      AttributeDefinitions:
        - AttributeName: pk
          AttributeType: S
        - AttributeName: sk
          AttributeType: S
      KeySchema:
        - AttributeName: pk
          KeyType: HASH
        - AttributeName: sk
          KeyType: RANGE
      StreamSpecification:
        StreamViewType: NEW_AND_OLD_IMAGES
      PointInTimeRecoverySpecification:
        PointInTimeRecoveryEnabled: true
      SSESpecification:
        SSEEnabled: true
      Tags:
        - Key: Project
          Value: Qualifier
        - Key: Stage
          Value: !Ref Stage
```

### Table Naming Convention

- Use descriptive names: `events`, `wizard-steps`, `conversions`
- No stage prefixes (separate accounts handle isolation)
- Use hyphens for multi-word table names

## S3 Bucket Patterns

### Standard Bucket Configuration

```yaml
Resources:
  MyBucket:
    Type: AWS::S3::Bucket
    Properties:
      BucketName: !Sub 'my-bucket-${AWS::AccountId}'
      VersioningConfiguration:
        Status: Enabled
      BucketEncryption:
        ServerSideEncryptionConfiguration:
          - ServerSideEncryptionByDefault:
              SSEAlgorithm: AES256
      PublicAccessBlockConfiguration:
        BlockPublicAcls: true
        BlockPublicPolicy: true
        IgnorePublicAcls: true
        RestrictPublicBuckets: true
      LifecycleConfiguration:
        Rules:
          - Id: DeleteOldVersions
            Status: Enabled
            NoncurrentVersionExpirationInDays: 30
      Tags:
        - Key: Project
          Value: Qualifier
        - Key: Stage
          Value: !Ref Stage
```

## API Gateway Patterns

### REST API Configuration

```yaml
Resources:
  MyApi:
    Type: AWS::Serverless::Api
    Properties:
      StageName: !Ref Stage
      Cors:
        AllowMethods: "'GET,POST,PUT,DELETE,OPTIONS'"
        AllowHeaders: "'Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token'"
        AllowOrigin: "'*'"
      DefinitionBody:
        swagger: '2.0'
        info:
          title: !Sub '${AWS::StackName}-api'
          version: '1.0'
        paths:
          /health:
            get:
              x-amazon-apigateway-integration:
                type: mock
                requestTemplates:
                  application/json: '{"statusCode": 200}'
                responses:
                  default:
                    statusCode: 200
                    responseTemplates:
                      application/json: '{"status": "healthy"}'
```

## Cross-Stack References

### Exporting Resources

```yaml
Outputs:
  TableName:
    Description: DynamoDB table name
    Value: !Ref MyTable
    Export:
      Name: !Sub '${AWS::StackName}-table-name'
  
  TableArn:
    Description: DynamoDB table ARN
    Value: !GetAtt MyTable.Arn
    Export:
      Name: !Sub '${AWS::StackName}-table-arn'
```

### Importing Resources

```yaml
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Properties:
      Environment:
        Variables:
          TABLE_NAME: !ImportValue 'hq-ddb-events-table-name'
      Policies:
        - Statement:
            - Effect: Allow
              Action:
                - dynamodb:GetItem
                - dynamodb:PutItem
              Resource: !ImportValue 'hq-ddb-events-table-arn'
```

## Security Patterns

### IAM Policies

Use least privilege principle:

```yaml
Policies:
  - DynamoDBCrudPolicy:
      TableName: !Ref MyTable
  - S3ReadPolicy:
      BucketName: !Ref MyBucket
  - Statement:
      - Effect: Allow
        Action:
          - secretsmanager:GetSecretValue
        Resource: !Sub 'arn:aws:secretsmanager:${AWS::Region}:${AWS::AccountId}:secret:my-secret-*'
```

### Secrets Manager Integration

```yaml
Resources:
  MySecret:
    Type: AWS::SecretsManager::Secret
    Properties:
      Name: my-api-credentials
      Description: API credentials for external service
      SecretString: !Sub |
        {
          "api_endpoint": "https://api.example.com",
          "api_key": "placeholder-key",
          "client_id": "placeholder-id"
        }
```

## Monitoring and Observability

### CloudWatch Integration

All resources should include:

```yaml
Properties:
  # Enable X-Ray tracing
  Tracing: Active
  
  # CloudWatch log retention
  LoggingConfig:
    LogFormat: JSON
    LogGroup: !Sub '/aws/lambda/${AWS::StackName}-function'
```

### Alarms

```yaml
Resources:
  ErrorAlarm:
    Type: AWS::CloudWatch::Alarm
    Properties:
      AlarmName: !Sub '${AWS::StackName}-errors'
      AlarmDescription: Lambda function errors
      MetricName: Errors
      Namespace: AWS/Lambda
      Statistic: Sum
      Period: 300
      EvaluationPeriods: 2
      Threshold: 1
      ComparisonOperator: GreaterThanOrEqualToThreshold
      Dimensions:
        - Name: FunctionName
          Value: !Ref MyFunction
```

## Deployment Patterns

### SAM Configuration

Standard `samconfig.toml` structure:

```toml
version = 0.1

[default]
[default.global]
[default.global.parameters]
stack_name = "my-stack"
s3_bucket = "app-control-012345678901"
s3_prefix = "my-stack"
region = "us-west-2"
confirm_changeset = true
capabilities = "CAPABILITY_IAM"
parameter_overrides = [
  "Stage=dev"
]

[prod]
[prod.global]
[prod.global.parameters]
stack_name = "my-stack"
parameter_overrides = [
  "Stage=prod"
]

[staging]
[staging.global]
[staging.global.parameters]
stack_name = "my-stack"
parameter_overrides = [
  "Stage=staging"
]
```

### Deployment Commands

```bash
# Development
sam build && sam deploy --config-env default

# Staging
sam build && sam deploy --config-env staging

# Production
sam build && sam deploy --config-env prod
```

## Cost Optimization

### DynamoDB
- Use On-Demand billing for variable workloads
- Enable Point-in-Time Recovery only for critical tables
- Set appropriate TTL for temporary data

### Lambda
- Right-size memory allocation (128MB default)
- Use appropriate timeout values (30s default)
- Enable provisioned concurrency only when needed

### S3
- Use lifecycle policies to transition to cheaper storage classes
- Enable intelligent tiering for unknown access patterns
- Set appropriate retention policies