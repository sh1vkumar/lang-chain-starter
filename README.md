# LangChain Interactive Demo

A web-based interactive demo for exploring LangChain capabilities.

## Features

### Question Answering
- Ask questions and get clear, concise answers
- Uses GPT models for natural language understanding
- Supports general knowledge and specific queries

### Sentiment Analysis
- Analyze text sentiment (positive, negative, neutral)
- Provides detailed explanations for sentiment classification

### Text Summarization
- Summarizes long texts into 3-5 sentences
- Maintains key information while condensing content

### Text Generation
- Generates 200-300 word passages on any topic
- Creates coherent, well-structured content

### Code Generation
- Generates code in multiple programming languages
- Includes comments and explanations
- Supports Python, JavaScript, Java, C++, and SQL

### Translation
- Translates text to multiple languages
- Supports Spanish, French, German, Italian, Chinese, and Japanese

## Installation

```bash
cd langchain-starter
pip install -r requirements.txt
```

## Configuration

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` file and add your OpenAI API key:
```
OPENAI_API_KEY=your-openai-api-key-here
```

## Usage

```bash
streamlit run app.py
```

The application will open in your web browser at `http://localhost:8501`.

## Project Structure

```
langchain-starter/
├── app.py              # Main application with Streamlit interface
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables example
└── README.md           # Documentation
```

## Technologies Used

- **LangChain**: Framework for building LLM applications
- **Streamlit**: Web application framework for data science
- **OpenAI**: GPT models for text generation and analysis
- **python-dotenv**: Environment variables management

## Architecture

The application demonstrates several LangChain concepts:

### LLM Chains
- **Simple Chains**: Direct question-answering
- **Prompt Templates**: Reusable prompt structures
- **Memory**: Conversation history management
- **Sequential Chains**: Multi-step processing

### Components
- **LLM Integration**: OpenAI GPT models
- **Prompt Templates**: Structured prompt definitions
- **Chains**: Combining multiple components
- **Memory**: Conversation state management

## Learning Opportunities

### Basic Concepts
1. How LLMs work with LangChain
2. Creating and using prompt templates
3. Building simple chains
4. Memory management for conversations

### Advanced Concepts
1. Custom chain creation
2. Component integration
3. Error handling
4. Performance optimization

### Project Ideas
1. Add document processing capabilities
2. Implement RAG for knowledge base queries
3. Create a chatbot with conversation history
4. Add custom tool integrations
5. Build a specialized application

## Customization

### Adding New Features

You can add new features by:
1. Creating a new prompt template
2. Creating a new LLMChain instance
3. Adding a UI component in the Streamlit interface

### Modifying Existing Features

- **Temperature**: Adjust creativity of responses
- **Chain Types**: Experiment with different chain configurations
- **Memory Settings**: Customize conversation history management

## Troubleshooting

### API Key Issues
- Verify your OpenAI API key is correctly set in `.env`
- Check if your account has access to the required models
- Monitor API usage and limits

### Performance Issues
- Reduce response length by modifying prompts
- Adjust temperature parameter
- Implement caching for frequent queries

### Error Handling
- Check internet connectivity
- Verify OpenAI service status
- Review API quota limits

## License

MIT