"""
API Helper
Jenkins API integration for test tracking
"""

import requests
import time
from datetime import datetime
from config.config import Config
from config.logger import logger


class APIHelper:
    """API Helper for test execution tracking"""
    
    def __init__(self):
        self.config = Config
        self.pipeline_run_id = None
        self.test_start_time = None
        self.test_cases = []
        
    def before_all_tests(self):
        """Initialize pipeline run before all tests"""
        if not self.config.API_ENABLED:
            logger.info("API integration disabled")
            return
        
        try:
            logger.info("Initializing pipeline run...")
            
            payload = {
                "orgId": self.config.ORG_ID,
                "jobName": self.config.JOB_NAME,
                "buildNumber": self.config.BUILD_NUMBER,
                "buildUrl": self.config.BUILD_URL,
                "gitBranch": self.config.GIT_BRANCH,
                "gitCommit": self.config.GIT_COMMIT,
                "triggeredBy": self.config.TRIGGERED_BY,
                "status": "RUNNING",
                "startTime": datetime.now().isoformat(),
                "createdBy": self.config.CREATED_BY
            }
            
            response = requests.post(
                f"{self.config.API_BASE_URL}/pipeline-runs",
                json=payload,
                headers={"Authorization": f"Bearer {self.config.API_TOKEN}"},
                timeout=10
            )
            
            if response.status_code == 201:
                self.pipeline_run_id = response.json().get('id')
                logger.info(f"Pipeline run created: {self.pipeline_run_id}")
            else:
                logger.warning(f"Failed to create pipeline run: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Error initializing pipeline run: {str(e)}")
    
    def mark_test_start(self):
        """Mark test start time"""
        self.test_start_time = time.time()
    
    def after_each_test(self, test_name, status, error_message=None):
        """Record test case result"""
        if not self.config.API_ENABLED or not self.pipeline_run_id:
            return
        
        try:
            duration = int((time.time() - self.test_start_time) * 1000) if self.test_start_time else 0
            
            test_case = {
                "pipelineRunId": self.pipeline_run_id,
                "testName": test_name,
                "status": status,
                "duration": duration,
                "errorMessage": error_message,
                "executedAt": datetime.now().isoformat()
            }
            
            self.test_cases.append(test_case)
            
            response = requests.post(
                f"{self.config.API_BASE_URL}/test-cases",
                json=test_case,
                headers={"Authorization": f"Bearer {self.config.API_TOKEN}"},
                timeout=10
            )
            
            if response.status_code == 201:
                logger.debug(f"Test case recorded: {test_name}")
            else:
                logger.warning(f"Failed to record test case: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Error recording test case: {str(e)}")
    
    def after_all_tests(self):
        """Update pipeline run after all tests"""
        if not self.config.API_ENABLED or not self.pipeline_run_id:
            return
        
        try:
            total_tests = len(self.test_cases)
            passed_tests = len([tc for tc in self.test_cases if tc['status'] == 'PASSED'])
            failed_tests = len([tc for tc in self.test_cases if tc['status'] == 'FAILED'])
            
            payload = {
                "status": "FAILED" if failed_tests > 0 else "PASSED",
                "endTime": datetime.now().isoformat(),
                "totalTests": total_tests,
                "passedTests": passed_tests,
                "failedTests": failed_tests
            }
            
            response = requests.patch(
                f"{self.config.API_BASE_URL}/pipeline-runs/{self.pipeline_run_id}",
                json=payload,
                headers={"Authorization": f"Bearer {self.config.API_TOKEN}"},
                timeout=10
            )
            
            if response.status_code == 200:
                logger.info(f"Pipeline run updated: {total_tests} tests, {passed_tests} passed, {failed_tests} failed")
            else:
                logger.warning(f"Failed to update pipeline run: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Error updating pipeline run: {str(e)}")


# Global instance
api_helper = APIHelper()
