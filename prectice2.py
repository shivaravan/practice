Got it — you want a sample Python script that interacts with Jenkins.
The most common way is to use the python-jenkins library, which lets you connect to a Jenkins server, trigger jobs, and fetch build results.
Here’s a complete, runnable example:

Python Script to Trigger a Jenkins Job
Python#!/usr/bin/env python3
"""
Sample Python script to connect to Jenkins, trigger a job, and get build info.
Requires: pip install python-jenkins
"""

import jenkins
import sys
import time

# Jenkins server details
JENKINS_URL = "http://localhost:8080"  # Change to your Jenkins URL
USERNAME = "admin"                     # Jenkins username
API_TOKEN = "your_api_token_here"      # Get from Jenkins user settings
JOB_NAME = "my-sample-job"              # Jenkins job name

def main():
    try:
        # Connect to Jenkins
        server = jenkins.Jenkins(JENKINS_URL, username=USERNAME, password=API_TOKEN)
        user_info = server.get_whoami()
        version = server.get_version()
        print(f"Connected to Jenkins {version} as {user_info['fullName']}")

        # Trigger the job
        print(f"Triggering job: {JOB_NAME}")
        queue_id = server.build_job(JOB_NAME)
        print(f"Job queued with ID: {queue_id}")

        # Wait for the job to start and get build number
        build_number = None
        print("Waiting for job to start...")
        while build_number is None:
            time.sleep(2)
            try:
                build_info = server.get_job_info(JOB_NAME)
                build_number = build_info['lastBuild']['number']
            except KeyError:
                pass

        print(f"Job started with build number: {build_number}")

        # Wait for job completion
        while True:
            build_info = server.get_build_info(JOB_NAME, build_number)
            if not build_info['building']:
                print("Job completed.")
                print(f"Result: {build_info['result']}")
                break
            time.sleep(3)

    except jenkins.JenkinsException as e:
        print(f"Jenkins error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()


Setup Steps

Install the library:Bashpip install python-jenkins


Generate an API Token in Jenkins:

Go to Jenkins → Your Profile → Configure → API Token.


Create a job in Jenkins (e.g., my-sample-job).
Run the script:Bashpython3 jenkins_trigger.py




What This Script Does

Connects to Jenkins using username + API token.
Triggers a job.
Waits for the job to start.
Monitors until the job finishes.
Prints the final build result.


If you want, I can also give you a Python script that creates a Jenkins job dynamically instead of just triggering an existing one — useful for CI/CD automation.
Do you want me to prepare that version too?
