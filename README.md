# Perfecto-Playwright-Python-Demo

A demonstration project showcasing how to use **Playwright** with **Python** to run automated UI tests on the **Perfecto** cloud testing platform.

***

## Overview

This project provides a simple, practical example of integrating Playwright's Python test automation framework with Perfecto’s cloud-based device and browser infrastructure. It covers:

- Connecting to Perfecto's Continuous Delivery Platform (CDP) using WebSocket endpoints
- Defining Playwright test scripts that run remotely on Perfecto devices
- Setting up authentication via security tokens
- Using Playwright’s async Python API for reliable cross-browser cross-device testing

***

## Features

- Playwright async tests configured for Perfecto CDP cloud execution  
- Sample test scripts navigating web pages and asserting UI elements  
- Customizable device and browser capabilities for varied test environments  
- Efficient use of pytest fixtures with Playwright pages for scalability  
- Graceful setup/teardown handling with async context management  

***

## Getting Started

### Prerequisites

- Python 3.8+
- Playwright Python package (`pip install playwright`)
- Perfecto cloud subscription with access credentials (security token, cloud endpoint)
- Installed Playwright browsers: `playwright install`

### Installation

1. Clone the repository:

    ```bash
    git clone https://github.com/youruser/Perfecto-Playwright-Python-Demo.git
    cd Perfecto-Playwright-Python-Demo
    ```

2. Create and activate a virtual environment (recommended):

    ```bash
    python -m venv venv
    source venv/bin/activate      # On Windows: venv\Scripts\activate
    ```

3. Install dependencies:

    ```bash
    pip install -r requirements.txt
    playwright install
    ```

4. Configure environment variables or modify `config.py` for your Perfecto endpoint and security token.

***

## Usage

### Running Tests Locally with Perfecto Integration

```bash
pytest tests/
```

The tests will connect to Perfecto's CDP endpoint, launch browsers/devices with specified capabilities, execute Playwright automation commands, and report results.

***

## Project Structure

```
.
├── tests/                     # Test scripts using Playwright
│   └── test_sample.py
├── conftest.py                # Pytest fixtures for browser/page setup
├── config.py                  # Configuration for Perfecto endpoint and tokens
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── ...
```

***

## Configuration

Modify `config.py` or set environment variables such as:

- `PERFECTO_CLOUD_NAME`: Your Perfecto cloud name
- `PERFECTO_SECURITY_TOKEN`: Your Perfecto security token

Example WebSocket endpoint constructed as:

```
wss://{PERFECTO_CLOUD_NAME}.perfectomobile.com/websocket
```

***

## Contributing

Pull requests welcome! Feel free to open issues for bugs or feature requests.

***

## License

Specify your license here (e.g., MIT License)

***

## References

- [Playwright Python Documentation](https://playwright.dev/python/)
- [Perfecto Cloud Documentation](https://help.perfecto.io/)
- [Pytest Documentation](https://docs.pytest.org/)

***

This demo project aims to accelerate your Playwright automation journey on Perfecto’s powerful cloud testing platform. Enjoy scaling your UI testing efficiently!

Sources
[1] jehna/readme-best-practices https://github.com/jehna/readme-best-practices
[2] othneildrew/Best-README-Template: An awesome ... https://github.com/othneildrew/Best-README-Template
[3] Basic writing and formatting syntax https://docs.github.com/github/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
[4] GitHub README Templates - Creating a good ... https://www.reddit.com/r/programming/comments/l0mgcy/github_readme_templates_creating_a_good_readme_is/
[5] README Best Practices https://tilburgsciencehub.com/topics/collaborate-share/share-your-work/content-creation/readme-best-practices/
[6] Make a README https://www.makeareadme.com
[7] How to Write a Good README File for Your GitHub Project https://www.freecodecamp.org/news/how-to-write-a-good-readme-file/
[8] Best practices for repositories https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories
[9] About the repository README file https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
