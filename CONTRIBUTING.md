# Contributing to pwl-reading-companion

Thank you for your interest in contributing to pwl-reading-companion! We welcome all kinds of contributions, including bug reports, feature requests, documentation improvements, and code contributions.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Suggesting Enhancements](#suggesting-enhancements)
  - [Contributing Code](#contributing-code)
  - [Improving Documentation](#improving-documentation)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guide](#style-guide)

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating a bug report, please check the existing issues to see if the problem has already been reported. If it has, add a comment to the existing issue instead of opening a new one.

When you create a bug report, please include:

- A clear and descriptive title
- A description of the steps to reproduce the issue
- Expected behavior vs. actual behavior
- Your environment details (Python version, OS, etc.)
- Any relevant error messages or logs

### Suggesting Enhancements

We welcome feature suggestions! When suggesting an enhancement:

- Use a clear and descriptive title
- Describe the feature in detail
- Explain why it would be useful
- Provide examples of how it would work

### Contributing Code

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Commit your changes following our commit message conventions
5. Push to your branch (`git push origin feature/amazing-feature`)
6. Open a Pull Request

### Improving Documentation

Documentation improvements are always appreciated! This includes:

- Fixing typos or grammar errors
- Clarifying explanations
- Adding examples
- Updating outdated information

## Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/yourusername/pwl-reading-companion.git
   cd pwl-reading-companion
   ```

2. Install the package in development mode with all optional dependencies:
   ```bash
   pip install -e ".[dev,llm]"
   ```

3. Run the test suite to ensure everything is working:
   ```bash
   pytest
   ```

## Pull Request Process

1. Ensure your code passes all tests: `pytest`
2. Update documentation as needed
3. Add tests for new features or bug fixes
4. Make sure your commit messages are clear and descriptive
5. Submit your Pull Request with a clear description of the changes

## Style Guide

- Follow the existing code style
- Use meaningful variable and function names
- Add comments only for complex logic
- Keep functions small and focused
- Write tests for new functionality

## License

By contributing to this project, you agree that your contributions will be licensed under the MIT License.
