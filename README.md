# Threat Intelligence Feed Integrator

A production-quality mini Threat Intelligence Platform (TIP) designed for Security Operations Center (SOC) use. This project aggregates, processes, stores, tags, and visualizes Indicators of Compromise (IOCs) from multiple threat intelligence sources.

## Features

- **IOC Aggregation**: Collect threat intelligence from AlienVault OTX API
- **Data Normalization**: Standardize IOC data into consistent JSON format
- **Automatic Tagging**: Classify threats (malware, phishing, C2, IP, domain, URL)
- **Database Storage**: Store IOCs in MongoDB with duplicate prevention
- **REST API**: FastAPI endpoints for SOC integration
- **Dashboard**: Web-based visualization using Bootstrap and Chart.js
- **Automation**: Scheduled ingestion every 10 minutes
- **Extensible**: Placeholder for additional sources (VirusTotal, AbuseIPDB, MISP)

## Architecture

```
threat-intel-platform/
├── app/
│   ├── main.py              # FastAPI application
│   ├── api/routes.py        # REST API endpoints
│   ├── collectors/
│   │   ├── otx.py          # AlienVault OTX collector
│   │   └── vt.py           # VirusTotal placeholder
│   ├── services/
│   │   ├── ingestion.py    # IOC ingestion service
│   │   └── tagging.py      # Automatic tagging engine
│   ├── database/db.py      # MongoDB connection
│   └── models/ioc.py       # IOC data model
├── scripts/scheduler.py     # Background ingestion scheduler
├── frontend/index.html      # Web dashboard
├── .env.example            # Environment variables template
├── requirements.txt        # Python dependencies
└── run.py                  # Application entry point
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- MongoDB (local or cloud instance)
- AlienVault OTX API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/DevangDeshmukh170/soc_tool.git
   cd threat-intel-platform
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your actual values
   ```

5. **Start MongoDB**
   - For local MongoDB: `mongod`
   - Or use MongoDB Atlas and update MONGO_URI

### Running the Application

1. **Start the FastAPI server**
   ```bash
   python run.py
   ```
   The API will be available at http://localhost:8000

2. **Start the ingestion scheduler** (in a separate terminal)
   ```bash
   python scripts/scheduler.py
   ```

3. **View the dashboard**
   Open `frontend/index.html` in your web browser

## API Endpoints

- `GET /iocs` - Retrieve all IOCs
- `GET /iocs/stats` - Get IOC statistics by type and tags
- `GET /iocs/{type}` - Filter IOCs by type (ip, domain, url, hash)

## Configuration

### Environment Variables

- `OTX_API_KEY`: Your AlienVault OTX API key
- `MONGO_URI`: MongoDB connection string

### IOC Types

- `ip`: IP addresses (IPv4/IPv6)
- `domain`: Domain names
- `url`: URLs
- `hash`: File hashes

### Tags

Automatically applied based on pulse titles:
- `malware`: Malware-related IOCs
- `phishing`: Phishing-related IOCs
- `c2`: Command and Control IOCs

## Screenshots

*[Add screenshots of the dashboard here]*

## Future Improvements

- Integration with additional threat intelligence sources (VirusTotal, AbuseIPDB, MISP)
- Advanced filtering and search capabilities
- Alerting system for new IOCs
- User authentication and role-based access
- Docker containerization
- API rate limiting and caching
- Comprehensive logging and monitoring

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This tool is for educational and security research purposes only. Ensure you comply with all applicable laws and terms of service when using threat intelligence APIs.