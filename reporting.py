import json
from typing import Optional, List, Union
from playwright.async_api import Page


class CustomReporterConfig:
    """Custom reporter for test execution tracking."""
    
    def on_test_begin(self, page, test_context):
        """Called when a test begins."""
        test_name = getattr(test_context, 'title', 'Unknown test')
        page.evaluate("perfecto:report:testStart", json.dumps({"name": test_name}))
        print(f"Test started: {test_name}")
    
    def on_step_begin(self, page, test_context, parent_step, step):
        """Called when a test step begins."""
        step_title = getattr(step, 'title', 'Unknown step')
        page.evaluate("perfecto:report:stepStart", json.dumps({"name": step_title}))
        print(f"Step started: {step_title}")
    
    def on_test_end(self, page, test_context, result):
        """Called when a test ends."""
        test_title = getattr(test_context, 'title', 'Unknown test')
        
        status = getattr(test_context, 'success', False)
        if not status and hasattr(result, 'error'):
            result['message'] = result.error
            
        page.evaluate("perfecto:report:testEnd", json.dumps(result))
        print(f"Test ended: {test_title} - Status: {status}")
    def on_error(self, page, error):
        """Called when an error occurs."""
        print(f"Error occurred: {error}")