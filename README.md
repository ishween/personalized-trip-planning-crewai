# Personalized Trip Planning Multi-Agent System

A sophisticated trip planning system built with CrewAI that uses multiple AI agents to create personalized travel itineraries.

## Features

- **Multi-Agent System**: Uses specialized AI agents for different aspects of trip planning
- **Personalized Recommendations**: Tailored suggestions based on user preferences
- **Comprehensive Planning**: Covers attractions, restaurants, transportation, and accommodations
- **Budget Optimization**: Plans within specified budget constraints
- **Real-time Information**: Uses web scraping and search tools for up-to-date information

## Setup Instructions

### 1. Virtual Environment Setup

The project is already configured with a virtual environment. To activate it:

```bash
# Option 1: Use the provided activation script
./activate.sh

# Option 2: Manual activation
source venv/bin/activate
```

### 2. Environment Variables

Create a `.env` file in the project root with your API keys:

```bash
# Copy the example file
cp .env.example .env

# Edit the .env file with your actual API keys
nano .env
```

Required API keys:
- `GOOGLE_API_KEY`: Your Google API key for Gemini model access

### 3. Dependencies

All dependencies are already installed in the virtual environment. If you need to reinstall:

```bash
pip install -r requirements.txt
```

## Usage

1. **Activate the virtual environment**:
   ```bash
   source venv/bin/activate
   ```

2. **Run the trip planning system**:
   ```bash
   python mainfile.py
   ```

3. **Follow the prompts** to input your trip preferences:
   - Destination
   - Duration
   - Budget
   - Interests
   - Travel dates

## Project Structure

```
personalisedTripMultiTask/
├── mainfile.py          # Main application file
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
├── .gitignore          # Git ignore rules
├── activate.sh         # Virtual environment activation script
├── venv/               # Virtual environment directory
└── README.md           # This file
```

## Dependencies

- **CrewAI**: Multi-agent framework
- **LangChain**: LLM integration
- **Google Gemini**: AI model for natural language processing
- **Web Scraping Tools**: For real-time information gathering
- **Pydantic**: Data validation and settings management

## Troubleshooting

### Common Issues

1. **Import Errors**: Make sure the virtual environment is activated
2. **API Key Errors**: Verify your `.env` file contains valid API keys
3. **Permission Errors**: Ensure the activation script is executable (`chmod +x activate.sh`)

### Getting Help

If you encounter issues:
1. Check that all dependencies are installed: `pip list`
2. Verify your Python version: `python --version` (should be 3.8+)
3. Ensure API keys are properly set in the `.env` file

## Development

To contribute to this project:

1. Activate the virtual environment
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is for educational and personal use.
