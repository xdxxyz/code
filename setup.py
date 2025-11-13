from setuptools import setup, find_packages

setup(
    name='bookkeeping_system',
    version='0.1.0',
    author='Your Name',
    author_email='your.email@example.com',
    description='A bookkeeping system for managing transactions, debts, and reports.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/yourusername/bookkeeping_system',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
    install_requires=[
        'pandas',  # For data manipulation and analysis
        'openpyxl',  # For Excel file handling
        'flask',  # If using Flask for web interface
        'sqlalchemy',  # For database interactions
    ],
)