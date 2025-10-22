# Employee Management Web Application

## Overview

This web application allows an **admin** to manage employee details including adding, updating, deleting, and retrieving employee records.

### Key features:

* Admin authentication and dashboard
* Add, update, delete, and view employee information
* Store employee files (like profile pictures) in S3
* Use RDS (MySQL) for structured employee data
* Hosted on EC2 for web access

## Architecture

The system is built using AWS services as follows:

| AWS Service               | Purpose                                              |
| ------------------------- | ---------------------------------------------------- |
| **EC2**                   | Hosts the web application (backend + frontend)       |
| **RDS (MySQL)**           | Stores employee records in a relational database     |
| **S3 Bucket**             | Stores employee-related files (e.g., profile images) |
| **IAM**                   | Provides secure access to AWS resources              |
| **Security Groups**       | Controls access to EC2 and RDS instances             |
| **Route 53 / Elastic IP** | Optional: for custom domain or static IP access      |

## Technologies Used

* **Backend:** Python (Flask/Django) or Node.js
* **Frontend:** HTML, CSS, JavaScript (or React.js)
* **Database:** MySQL on AWS RDS
* **File Storage:** AWS S3 Bucket
* **Deployment:** AWS EC2

## Prerequisites

* AWS Account with access to EC2, RDS, S3.
* Python 3.x installed on local machine.
* MySQL client (if testing locally).
* AWS CLI installed and configured.

## Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <project-folder>
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file with AWS credentials and database connection details:

```
AWS_ACCESS_KEY_ID=YOUR_ACCESS_KEY
AWS_SECRET_ACCESS_KEY=YOUR_SECRET_KEY
AWS_REGION=ap-south-1
RDS_HOST=employee.cr4c4c6s0dm7.ap-south-1.rds.amazonaws.com
RDS_PORT=3306
RDS_DB=employee_db
RDS_USER=admin
RDS_PASSWORD=yourpassword
S3_BUCKET=your-bucket-name
```

### 4. Run the Application Locally

```bash
python app.py
```

or if using Flask:

```bash
export FLASK_APP=app.py
flask run
```

The app will be accessible at `http://127.0.0.1:5000`.

## Deployment on AWS EC2

### Steps

1. Launch an EC2 instance (Ubuntu recommended).
2. SSH into EC2:

```bash
ssh -i "your-key.pem" ubuntu@<EC2-Public-IP>
```

3. Install Python, MySQL client, and necessary libraries.
4. Copy project files to EC2.
5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the web app:

```bash
python app.py
```

7. Make sure **Security Group** allows inbound **HTTP (80)** or the custom port used by the app.

## AWS RDS Configuration

### Steps

1. Launch a MySQL RDS instance.
2. Set `Publicly Accessible` to Yes (for testing).
3. Add your IP in Inbound Rules of the RDS security group (port 3306).
4. Connect from EC2 or local machine using credentials.

## AWS S3 Integration

* Store employee files (images, resumes, documents).
* Use `boto3` (Python) or AWS SDK (Node.js) to upload/download files.
* Ensure your IAM user has proper **S3 access permissions**.

## Security & Best Practices

* Never commit AWS credentials to source code; use `.env` or IAM roles.
* Use **HTTPS** for the web application.
* Regularly backup RDS database snapshots.
* Restrict RDS access using Security Groups to only EC2 instances.

## Future Enhancements

* Implement **role-based access control** for different admins.
* Add **search & filtering** on employee data.
* Add **audit logs** for tracking updates.
* Implement **serverless deployment** using AWS Lambda and API Gateway.

## Author

**Monisha**

* Email: `your-email@example.com`
* GitHub: `[your-github-link]`
