# Embedded Website App

This app provides an authentication flow before embedding a website (localhost:3000 with backend at localhost:8080) in an iframe.

## Architecture

- **Main App**: Runs on `localhost:8000` - Serves the frontend with authentication UI
## Setup

### Prerequisites

```bash
python3 --version  # Python 3.8+
```

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Running the App

You need to run both servers:


**Terminal  - Main App:**
```bash
python3 app.py
```

The app will be available at: `http://localhost:8000`

## Usage

1. Open your browser and navigate to `http://localhost:8000`
2. You'll see a login form with pre-filled credentials
3. Click "Sign In" to authenticate
4. After successful authentication, the website from `localhost:3000` will be displayed in an iframe

## Flow

1. User visits `localhost:8000`
2. Authentication request is sent to `localhost:8080/api/v1/auth/user/signin` 
3. If successful, an iframe loads content from `localhost:3000` 



## Default Credentials

- Email: dev@astrale.ai
- Password: dbnocodb
