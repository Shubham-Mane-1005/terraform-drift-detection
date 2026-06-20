\# Infrastructure Drift Detection and Automated Remediation



\## Project Overview



This project detects AWS infrastructure drift and automatically remediates the changes using AWS services and Terraform.



\## Objective



To identify unauthorized changes in Terraform managed AWS resources and restore them automatically.



\## Architecture Flow



Terraform

&#x20;  |

&#x20;  v

AWS EC2

&#x20;  |

&#x20;  v

AWS Config Rule

&#x20;  |

&#x20;  v

EventBridge

&#x20;  |

&#x20;  v

Lambda Remediation

&#x20;  |

&#x20;  v

DynamoDB Drift Logs





\## AWS Services Used



\- Terraform

\- Amazon EC2

\- AWS Config

\- Amazon EventBridge

\- AWS Lambda

\- DynamoDB

\- IAM

\- CloudWatch Logs





\## Workflow



1\. EC2 instance is created using Terraform.

2\. AWS Config monitors resource changes.

3\. Manual changes create infrastructure drift.

4\. Config marks resource as Non-Compliant.

5\. EventBridge triggers Lambda.

6\. Lambda restores expected configuration.





\## Project Status



Completed:

\- Terraform Infrastructure

\- AWS Config Rule

\- Lambda Function

\- EventBridge Rule

\- IAM Permissions



\## Author



Shubham Mane

