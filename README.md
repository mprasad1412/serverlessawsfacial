# Serverless Facial Recognition System on AWS

## 📌 Project Overview
This project is a fully functional, serverless facial recognition system designed for employee access control. It utilizes AWS cloud services to identify authorized personnel in real-time, providing a secure, scalable, and cost-efficient alternative to traditional card-based access systems.

The system allows users to upload a photo via a web interface. It then processes the image using AI to match it against a database of authorized employees and logs the access attempt (Granted/Denied) automatically.

## 🏗 Architecture
The solution is built on a **Serverless Architecture** to ensure zero server management and automatic scaling.

![Architecture Diagram](<img width="1024" height="590" alt="image" src="https://github.com/user-attachments/assets/5f5f8f5e-83c9-4793-9a74-6696edf9c717" />)


### **Workflow:**
1.  **User Interaction:** A user uploads a photo via the HTML/JavaScript web interface.
2.  **Authentication:** **Amazon Cognito** handles identity management, providing temporary credentials for secure S3 uploads.
3.  **Storage:** The image is stored in an **Amazon S3** "Visitor" bucket.
4.  **Trigger:** The S3 upload event triggers an **AWS Lambda** function.
5.  **Processing:**
    * **Amazon Rekognition** compares the uploaded face against an indexed collection of employee faces.
    * Based on a confidence threshold (80%), access is either **GRANTED** or **DENIED**.
6.  **Logging:** The result (Timestamp, Employee Name, Confidence Score, Status) is logged to **Amazon DynamoDB**.

## 🛠 Tech Stack & Services
* **Frontend:** HTML5, CSS3, JavaScript (AWS SDK)
* **Compute:** AWS Lambda (Python 3.12 Runtime)
* **AI/ML:** Amazon Rekognition (Facial analysis and comparison)
* **Storage:** Amazon S3 (Buckets for Visitors and Employees)
* **Database:** Amazon DynamoDB (NoSQL for audit logs)
* **Security:** Amazon Cognito (Identity Pools) & AWS IAM (Least-privilege roles)

## 🚀 Features
* **Real-time Identification:** Instant face matching using deep learning models.
* **Automated Auditing:** Every access attempt is immutably logged in DynamoDB.
* **Serverless:** No infrastructure to provision or manage.
* **Cost-Efficient:** Designed to run within the AWS Free Tier limitations.
* **Security:** Uses temporary credentials and role-based access control (RBAC).

## ⚙️ Setup & Configuration

### 1. AWS S3 Buckets
* Create two buckets:
    * `employee-faces-bucket`: Stores source images of authorized personnel.
    * `visitor-faces-bucket`: Stores images uploaded from the web interface.
* **CORS Configuration:** Enable CORS on the visitor bucket to allow browser uploads.

### 2. Amazon Rekognition
* Create a Face Collection via AWS CLI:
    ```bash
    aws rekognition create-collection --collection-id employee-faces --region ap-southeast-2
    ```
* Index employee images into the collection using `index-faces`.

### 3. Amazon DynamoDB
* Create a table named `facial-recognition-logs` with `id` as the Partition Key.

### 4. AWS Lambda
* Runtime: Python 3.12
* Trigger: S3 (All object create events from `visitor-faces-bucket`).
* **Environment Variables:** Configure `CollectionId` and `Table` name.
* **IAM Role:** Ensure the Lambda role has permissions for `RekognitionFullAccess`, `DynamoDBFullAccess`, and `S3ReadOnly`.

### 5. Frontend Configuration
In the `facial-recognition-connected.html`, update the AWS configuration constants:
```javascript
const IDENTITY_POOL_ID = 'ap-southeast-2:xxxx-xxxx-xxxx';
const BUCKET_NAME = 'your-visitor-bucket-name';
const DYNAMODB_TABLE = 'facial-recognition-logs';
const AWS_REGION = 'ap-southeast-2';
```

### 6. Screenshots
<img width="1918" height="1020" alt="webdemodenied" src="https://github.com/user-attachments/assets/4411cef0-dce4-443e-a0d0-d8a56fb0398c" />
<img width="1037" height="481" alt="dynamodbresults" src="https://github.com/user-attachments/assets/40339d29-1600-4872-b316-43e62b7c4918" />
<img width="1918" height="1026" alt="webdemogranted" src="https://github.com/user-attachments/assets/2832877b-8b0e-484f-95e2-bfca3bad1d0e" />

