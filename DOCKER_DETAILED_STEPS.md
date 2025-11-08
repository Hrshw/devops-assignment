# Detailed Steps: Creating Docker Image and Pushing to Docker Hub

## Part 1: Creating a Custom Docker Image for Python Hello World Application

### Step 1: Create the Python Application

**File: `app.py`**
- Created a Python Flask application that displays "Hello World!"
- The application runs on port 5000
- Includes a web interface with HTML styling

**File: `requirements.txt`**
- Contains Flask dependency: `Flask==2.3.3`

### Step 2: Create the Dockerfile

**File: `Dockerfile`**
```dockerfile
# Use the official Python base image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code into the container
COPY app.py .

# Expose the port that the application will run on
EXPOSE 5000

# Define the command to run the application
CMD ["python", "app.py"]
```

**Explanation of Dockerfile commands:**
- `FROM python:3.9-slim` - Uses official Python 3.9 slim image as base
- `WORKDIR /app` - Sets working directory inside container
- `COPY requirements.txt .` - Copies requirements file to container
- `RUN pip install...` - Installs Python dependencies
- `COPY app.py .` - Copies application code to container
- `EXPOSE 5000` - Exposes port 5000 for the application
- `CMD ["python", "app.py"]` - Command to run when container starts

### Step 3: Build the Docker Image

**Command:**
```bash
docker build -t devops-assignment-app .
```

**Explanation:**
- `docker build` - Command to build Docker image
- `-t devops-assignment-app` - Tags the image with name "devops-assignment-app"
- `.` - Uses current directory as build context (where Dockerfile is located)

**Expected Output:**
```
[+] Building 5.5s (10/10) FINISHED
 => [internal] load build definition from Dockerfile
 => [internal] load metadata for docker.io/library/python:3.9-slim
 => [1/5] FROM docker.io/library/python:3.9-slim
 => [2/5] WORKDIR /app
 => [3/5] COPY requirements.txt .
 => [4/5] RUN pip install --no-cache-dir -r requirements.txt
 => [5/5] COPY app.py .
 => exporting to image
 => => exporting layers
 => => naming to docker.io/library/devops-assignment-app:latest
```

### Step 4: Verify the Image was Created

**Command:**
```bash
docker images
```

**Expected Output:**
```
REPOSITORY              TAG        IMAGE ID       CREATED          SIZE
devops-assignment-app   latest     8c55b0f00407   25 minutes ago   200MB
python                  3.9-slim   2d97f6910b16   7 days ago       183MB
```

---

## Part 2: Pushing the Image to Docker Hub

### Step 1: Create Docker Hub Account

1. Go to https://hub.docker.com
2. Click "Sign Up" to create a free account
3. Verify email address
4. Note Docker Hub username (e.g., `hrshw`)

### Step 2: Login to Docker Hub

**Command:**
```bash
docker login
```

**Process:**
- Enter Docker Hub username when prompted
- Enter Docker Hub password when prompted
- You should see: "Login Succeeded"

**Expected Output:**
```
Username: hrshw
Password: ********
Login Succeeded
```

### Step 3: Tag the Image for Docker Hub

**Command:**
```bash
docker tag devops-assignment-app hrshw/devops-assignment-app:v1.0
```

**Explanation:**
- `docker tag` - Command to tag an existing image
- `devops-assignment-app` - Source image name (local image)
- `hrshw/devops-assignment-app:v1.0` - Target tag format: `username/repository-name:version`
  - `hrshw` -  Docker Hub username
  - `devops-assignment-app` - Repository name on Docker Hub
  - `v1.0` - Version tag

**Verify the tag:**
```bash
docker images
```

You should see both:
- `devops-assignment-app:latest` (original)
- `hrshw/devops-assignment-app:v1.0` (tagged for Docker Hub)

### Step 4: Push the Image to Docker Hub

**Command:**
```bash
docker push hrshw/devops-assignment-app:v1.0
```

**Explanation:**
- `docker push` - Command to upload image to Docker Hub
- `hrshw/devops-assignment-app:v1.0` - The tagged image to push

**Expected Output:**
```
The push refers to repository [docker.io/hrshw/devops-assignment-app]
v1.0: Pushing [==================================================>]  200MB
v1.0: digest: sha256:3a03698e05c5dfce61db94cbf0529a130e92fa8875fff80cf2e3c78c8be12647 size: 1234
```

**Note:** The push may take several minutes depending on internet speed.

### Step 5: Verify on Docker Hub

1. Go to https://hub.docker.com
2. Login with your credentials
3. Navigate to repositories: https://hub.docker.com/repositories/hrshw
4. You should see `devops-assignment-app` listed
5. Click on it to view details: https://hub.docker.com/repository/docker/hrshw/devops-assignment-app/general

---

## Part 3: Running the Container in Local Environment

### Step 1: Run the Container

**Command:**
```bash
docker run -p 5000:5000 devops-assignment-app
```

**Explanation:**
- `docker run` - Command to run a container from an image
- `-p 5000:5000` - Port mapping: `host-port:container-port`
  - Maps port 5000 on local machine to port 5000 in the container
- `devops-assignment-app` - Name of the image to run

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://172.17.0.2:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 123-652-697
```

### Step 2: Test the Application

1. Open your web browser
2. Navigate to: `http://localhost:5000`
3. You should see the "Hello World!" page with:
   - Welcome message
   - Information about the DevOps Assignment
   - Container information

### Step 3: Stop the Container

**Method 1: Using Keyboard**
- Press `Ctrl+C` in the terminal where the container is running

**Method 2: Using Docker Commands**
1. Open a new terminal
2. List running containers:
   ```bash
   docker ps
   ```
3. Stop the container:
   ```bash
   docker stop <container_id>
   ```
   Replace `<container_id>` with the actual container ID from `docker ps`

### Step 4: (Optional) Run Container in Background

**Command:**
```bash
docker run -d -p 5000:5000 devops-assignment-app
```

**Explanation:**
- `-d` - Runs container in detached mode (background)
- Container will continue running even after closing terminal

**To stop background container:**
```bash
docker ps
docker stop <container_id>
```

---

## Summary of All Commands

### Building and Running Locally:
```bash
# Build image
docker build -t devops-assignment-app .

# List images
docker images

# Run container
docker run -p 5000:5000 devops-assignment-app

# List running containers
docker ps

# Stop container
docker stop <container_id>
```

### Pushing to Docker Hub:
```bash
# Login to Docker Hub
docker login

# Tag image
docker tag devops-assignment-app hrshw/devops-assignment-app:v1.0

# Push to Docker Hub
docker push hrshw/devops-assignment-app:v1.0
```

### Pulling and Running from Docker Hub:
```bash
# Pull image from Docker Hub
docker pull hrshw/devops-assignment-app:v1.0

# Run the pulled image
docker run -p 5000:5000 hrshw/devops-assignment-app:v1.0
```

---

## Files Required

1. **app.py** - Python Flask application
2. **requirements.txt** - Python dependencies
3. **Dockerfile** - Docker image configuration
4. **.dockerignore** (optional) - Files to exclude from build

---

## Troubleshooting

### Issue: Port 5000 already in use
**Solution:** Use a different port:
```bash
docker run -p 5001:5000 devops-assignment-app
```
Then access at `http://localhost:5001`

### Issue: Cannot connect to Docker daemon
**Solution:** Make sure Docker Desktop is running

### Issue: Push fails with authentication error
**Solution:** Run `docker login` again

### Issue: Image not found
**Solution:** Make sure you're in the directory containing the Dockerfile when building
