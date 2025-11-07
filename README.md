# El País Web Scraper

A Python web scraper that extracts articles from El País Opinion section, translates them to English, and performs cross-browser testing using BrowserStack.

## Features

- ✅ Scrapes articles from El País Opinion section
- ✅ Downloads and saves article images
- ✅ Translates Spanish titles to English using RapidAPI
- ✅ Analyzes word frequency in translated titles
- ✅ Cross-browser testing with BrowserStack (Chrome, Firefox, Edge, Mobile Chrome)
- ✅ Docker support for containerized deployment

## Quick Start

### Prerequisites

- Python 3.11+
- Chrome browser (for local testing)
- BrowserStack account
- RapidAPI account

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd browserstack_assignment
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env .env.local
# Edit .env.local with your credentials
```

4. Run the scraper:
```bash
python main.py
```

## Docker Usage

### 🐳 Quick Start with Docker Hub

**Pull and run the pre-built image:**

```bash
# Pull the image from Docker Hub
docker pull rahulshahz/elpais-scraper:latest

# Run with your credentials
docker run -e BROWSERSTACK_USERNAME=your_username \
           -e BROWSERSTACK_ACCESS_KEY=your_access_key \
           -e RAPIDAPI_KEY=your_rapidapi_key \
           -v $(pwd)/images:/app/images \
           rahulshahz/elpais-scraper:latest
```

**Docker Hub Repository:** [rahulshahz/elpais-scraper](https://hub.docker.com/r/rahulshahz/elpais-scraper)

### Using Docker Compose (Recommended)

1. Set environment variables:
```bash
export BROWSERSTACK_USERNAME=your_username
export BROWSERSTACK_ACCESS_KEY=your_access_key
export RAPIDAPI_KEY=your_rapidapi_key
```

2. Run with Docker Compose:
```bash
docker-compose up --build
```

### Build from Source

```bash
# Build the image locally
docker build -t elpais-scraper .

# Run the local build
docker run -e BROWSERSTACK_USERNAME=your_username \
           -e BROWSERSTACK_ACCESS_KEY=your_access_key \
           -e RAPIDAPI_KEY=your_rapidapi_key \
           -v $(pwd)/images:/app/images \
           elpais-scraper
```

### 📦 Publishing to Docker Hub

For maintainers to publish updates:

```bash
# Build for multiple architectures
docker buildx build --platform linux/amd64,linux/arm64 \
  -t rahulshahz/elpais-scraper:latest \
  -t rahulshahz/elpais-scraper:v1.0.0 \
  --push .

# Or build and push for single architecture
docker build -t rahulshahz/elpais-scraper:latest .
docker push rahulshahz/elpais-scraper:latest
```

## Configuration

### Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `BROWSERSTACK_USERNAME` | Your BrowserStack username | Yes |
| `BROWSERSTACK_ACCESS_KEY` | Your BrowserStack access key | Yes |
| `RAPIDAPI_KEY` | Your RapidAPI key for translation service | Yes |

### Browser Configuration

The scraper tests on the following browsers via BrowserStack:
- Chrome (Windows 11)
- Chrome (Google Pixel 7)
- Firefox (macOS Monterey)
- Edge (Windows 10)
- Chrome (Samsung Galaxy S23)


## Output

The scraper provides:

1. **Spanish Article Content**: Original titles and content
2. **English Translations**: Translated article titles
3. **Word Analysis**: Words repeated more than twice in titles
4. **Article Images**: Downloaded and saved locally
5. **JSON Results**: Complete results printed to console

### Example Output

```
Article 1:
  Spanish Title: Primer golpe a Trump en las urnas
  English Title: First blow to Trump at the polls
  Spanish Content: Un musulmán neoyorquino autoproclamado...
  Image: images/articles/article_1.jpg

📊 Words repeated more than twice in this test:
   'to': 3 times
```

## API Services

### Translation Service

Uses RapidAPI's Rapid Translate Multi Traduction service:
- Endpoint: `https://rapid-translate-multi-traduction.p.rapidapi.com/t`
- Fallback: googletrans library

### BrowserStack Integration

Configured for parallel testing across:
- Desktop browsers (Chrome, Firefox, Edge)
- Mobile browsers (Chrome on Android/iOS devices)

## Error Handling

- Network timeouts and retries
- Graceful fallbacks for translation services
- Browser session cleanup
- Image download error handling

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is for educational purposes only.

## Support

For issues and questions:
1. Check the existing issues
2. Create a new issue with detailed information
3. Include logs and environment details