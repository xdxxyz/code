# Account Book System

## Overview
The Account Book System is a comprehensive application designed to manage personal finances. It allows users to record transactions, manage debts, generate reports, and utilize templates for efficient bookkeeping.

## Features
- **User Management**: Register, login, and manage user accounts.
- **Transaction Management**: Create, update, delete, and search for transaction records.
- **Tag Management**: Organize transactions with customizable tags.
- **Template Management**: Use predefined templates for quick transaction entries.
- **Debt Management**: Track debts, calculate interest, and check overdue statuses.
- **Report Generation**: Generate daily, monthly, and yearly reports, with options to export to Excel.

## Project Structure
```
account-book-system
├── src
│   ├── main.py                # Entry point of the application
│   ├── models                 # Contains data models
│   ├── services               # Contains business logic services
│   ├── controllers            # Manages requests and responses
│   ├── database               # Handles database operations
│   ├── utils                  # Utility functions
│   └── config.py              # Configuration settings
├── tests                      # Contains unit tests for the application
├── requirements.txt           # Lists project dependencies
├── .gitignore                 # Specifies files to ignore in Git
└── README.md                  # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd account-book-system
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Run the application:
   ```
   python src/main.py
   ```
2. Follow the on-screen instructions to manage your account book.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for details.