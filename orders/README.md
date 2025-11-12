# Manual Gaming Top-Up Project

## Requirements:
- Python 3.x
# Manual Gaming Top-Up Project

## Overview
This is a simple **Django-based manual gaming top-up system** where users can submit top-up requests for games, and the requests can be managed through the Django admin panel.

## Requirements
- Python 3.x
- MySQL 5.7 or higher
- pip

## Setup Instructions

### 1. Install MySQL
Download and install **MySQL** from [MySQL Downloads](https://dev.mysql.com/downloads/installer/).

During installation, create a **MySQL database** named `manual_topup_db`.

### 2. Clone the Project
Clone the repository to your local machine:

```bash
git clone https://github.com/yourusername/manual_topup.git
cd manual_topup

Create a Virtual Environment

Create a virtual environment to isolate dependencies for the project:

python -m venv myenv


Activate the virtual environment:

On Windows:

myenv\Scripts\activate

4. Install Dependencies

Install the required Python packages listed in the requirements.txt:

pip install -r requirements.txt

5. Configure the Database

Import the Database:

Open MySQL and create a new database (if not already created):

CREATE DATABASE manual_topup_db;


Import the database dump file:

mysql -u root -p manual_topup_db < C:\path\to\topupdb.sql


Database Configuration in Django:
Update your settings.py file with the following database settings

6. Apply Migrations

Run the following command to apply migrations to the database:

python manage.py migrate

7. Run the Development Server

To start the development server, run:

python manage.py runserver
Once the server is running, you can access the application by navigating to http://127.0.0.1:8000/
 in your browser.

8. Access the Admin Panel

You can log in to the Django admin panel by visiting http://127.0.0.1:8000/admin
.

Create a superuser to access the admin panel by running:

python manage.py createsuperuser

9. Exported Database:

The topupdb.sql file contains the full database schema and data. It can be used to set up the project on a different machine or environment.