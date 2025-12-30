# AWS Serverless Task Tracker

A simple serverless web application to manage tasks using AWS services. Users can log in, add tasks, view tasks, and delete tasks. Fully serverless architecture using S3, Lambda, API Gateway, DynamoDB, and Cognito.

## 🚀 Features
- User authentication using Amazon Cognito
- Create, view, and delete tasks
- Fully serverless architecture
- Secure APIs using JWT

## 🛠️ AWS Services Used
- Amazon S3 (Frontend hosting)
- AWS Lambda (Backend logic)
- Amazon API Gateway (REST APIs)
- Amazon DynamoDB (Database)
- Amazon Cognito (Authentication)

## 📁 Project Structure
aws-serverless-task-tracker/
├─ frontend/         # HTML, CSS, JS files
├─ backend/lambda    # Lambda functions
├─ screenshots/      # Screenshots of app
└─ README.md         # This file

## 📸 Screenshots

![Cognito page](screenshots/cognito.png)
![Login Page](screenshots/login.png)
![Task List](screenshots/task-completion)
![adding task](screenshots/add-task.png)
![deleting task](screenshots/delete-task.png)

## 📝 Usage
1. Open the cloudfront hosted frontend URL: `https://d1bug3wqj3xa6v.cloudfront.net/`
2. Log in using Cognito credentials.
   -email=    `test@gmail.com`
   -password= `Tt@01012001`
3. Add new tasks using the form.
4. View tasks.
5. Delete tasks if needed.

## ⚙️ Setup & Deployment

### Frontend (S3 / CloudFront)
1. Upload the `frontend/` folder to an S3 bucket.
2. Enable **Static Website Hosting** on the S3 bucket.
3. Create a **CloudFront distribution** to serve your S3 website with CDN for faster loading.
4. Frontend URL: `https://d1bug3wqj3xa6v.cloudfront.net/`

### Backend (Lambda & API Gateway)
1. Deploy Lambda functions from the `backend/lambda` folder.
2. Create API Gateway endpoints and connect them to the respective Lambda functions.
3. Enable CORS.
4. Deploy the API.

### Authentication (Cognito)
1. Use Cognito User Pool for login/signup.
2. Demo credentials (for testing):
   - Email:    `test@gmail.com`
   - Password: `Tt@01012001`