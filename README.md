# 🔳 Vaibhav's QR Code Generator Pro

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.0+-red.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Author](https://img.shields.io/badge/Author-Vaibhav-blueviolet.svg)](https://github.com/Vrathore03)

A modern, user-friendly web application built with Streamlit by **Vaibhav Rathore** for generating custom QR codes. Supports multiple data types, extensive customization, and logo embedding with professional-grade error correction.

## 📋 Table of Contents

- [Features](#-features)
- [Installation](#-installation)
- [Usage](#-usage)
- [Customization](#-customization)
- [API Integration](#-api-integration)
- [Architecture](#-architecture)
- [Performance](#-performance)
- [Security](#-security)
- [Roadmap](#-roadmap)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)
- [Contributing](#-contributing)
- [Changelog](#-changelog)
- [License](#-license)
- [Support](#-support)

## ✨ Features

- **🎯 Multiple Input Types**
  - Plain text messages
  - WiFi network credentials
  - Email addresses
  - Phone numbers
  - Digital business cards (vCard)

- **🎨 Advanced Customization**
  - Adjustable size and border
  - Custom colors (foreground/background)
  - Error correction levels
  - Logo embedding with transparency

- **🚀 User Experience**
  - Intuitive web interface
  - Real-time QR generation
  - Download as PNG
  - Responsive design

- **🔧 Technical Features**
  - High error correction for logos
  - API integration for URL shortening
  - Robust error handling

## 📦 Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Basic Usage

1. Select input type from dropdown
2. Enter your data
3. Customize appearance (optional)
4. Upload logo (optional)
5. Download QR code

### Input Types Guide

| Type | Description | Example |
|------|-------------|---------|
| Text | Any text message | "Hello World" |
| URL | Web addresses | "https://github.com" |
| WiFi | Network credentials | SSID + Password |
| Email | Email addresses | "user@example.com" |
| Phone | Phone numbers | "+1234567890" |
| vCard | Contact cards | Full contact info |

### Advanced Features

- **Logo Embedding**: Upload PNG with transparency
- **Color Customization**: Choose QR and background colors
- **Size Control**: Adjust module size and border
- **Error Correction**: Select appropriate level for use case

## 🎨 Customization Options

| Option | Range | Description |
|--------|-------|-------------|
| Error Correction | L/M/Q/H | Damage recovery capability |
| Box Size | 5-20 | QR module thickness |
| Border | 1-10 | White space around QR |
| Colors | Any | Foreground/background |
| Logo | PNG | Center embedding |

## 🔗 API Integration

### TinyURL API
- Automatically shortens URLs for cleaner QR codes
- No API key required
- Graceful fallback to original URL on failure

## 🏗️ Architecture

The application is built using Streamlit for the frontend and Python's `qrcode` library for QR code generation. The app supports multiple data types and advanced customization options. The architecture is modular, allowing easy extension and maintenance.

```
Streamlit UI <--> QR Code Generator Module <--> Image Processing (Pillow) <--> External APIs (TinyURL)
```

## ⚡ Performance

- Real-time QR code generation with caching for repeated inputs
- Optimized image processing with Pillow
- Minimal external API calls with fallback mechanisms

## 🔒 Security

- All QR code generation is done locally; no user data is sent to external servers except optional URL shortening
- URL shortening uses TinyURL API with no API key required
- No data is stored or logged

## 🛣️ Roadmap

- Add support for more QR code data types (e.g., Bitcoin, PayPal)
- Implement user accounts and saved QR codes
- Add dark mode and more themes
- Mobile app version
- Analytics dashboard for QR code scans

## 🛠️ Troubleshooting

- Ensure Python 3.7+ and dependencies are installed
- Check network connection for URL shortening
- Use high error correction for logos
- Report issues on GitHub

## ❓ FAQ

**Q:** Can I use this offline?  
**A:** Yes.

**Q:** What image formats are supported for logos?  
**A:** PNG with transparency is recommended.

**Q:** How large can the QR code be?  
**A:** Up to 2953 characters depending on error correction.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# Format code
black .
```

### v1.0.0 - Initial Release
- Basic QR code generation
- Multiple input types
- Logo embedding
- URL shortening

### v1.1.0 - Improvements
- Added themes and color presets
- Enhanced UI design
- Performance optimizations

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Issues**: [GitHub Issues](https://github.com/Vrathore03/qr-generator/issues)
- **Discussions**: [GitHub Discussions](https://github.com/Vrathore03/qr-generator/discussions)
- **Email**: rathorevaibhav297@gmail.com

## 🙏 Acknowledgments

- [Streamlit](https://streamlit.io/) for the amazing web app framework
- [qrcode](https://github.com/lincolnloop/python-qrcode) for QR generation
- [Pillow](https://python-pillow.org/) for image processing
- [TinyURL](https://tinyurl.com/) for URL shortening service

---

**Made with ❤️ by Vaibhav using Python**

