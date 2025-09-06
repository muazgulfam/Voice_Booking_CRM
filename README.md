# AI Voice Booking Platform for CRM

An intelligent voice-powered booking system that allows customers to make esports arena reservations through natural voice conversations.

## 🎯 Features

- **Voice Interaction**: Natural speech-to-text and text-to-speech processing
- **Smart Booking**: Automated booking workflow for gaming sessions
- **CRM Integration**: Customer and arena management system
- **Multi-language Support**: Built-in support for various languages and accents
- **Real-time Availability**: Live availability checking and booking confirmation

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: MongoDB
- **Speech-to-Text**: OpenAI Whisper
- **Text-to-Speech**: Coqui TTS
- **NLP**: Custom intent processing (Rasa integration planned)
- **Authentication**: JWT (planned)

## 📋 Prerequisites

- Python 3.8+
- MongoDB
- Virtual environment (recommended)

## 🚀 Installation

### 1. Clone the repository
```bash
git clone https://github.com/muazgulfam/Voice_Booking_CRM.git
cd Voice_Booking_CRM
```

### 2. Create and activate virtual environment
```bash
python -m venv venv38
source venv38/bin/activate  # On Windows: venv38\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up MongoDB
- Install MongoDB locally or use MongoDB Atlas
- Create database: `esports_booking_crm`

### 5. Seed the database
```bash
python -m app.scripts.seed_data
```

### 6. Run the server
```bash
python run.py
```

The server will start at `http://127.0.0.1:8000`

## 📖 API Documentation

Once the server is running, visit:
- **Interactive Docs**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc

## 🧪 Testing

Run the comprehensive Week 1 status test:
```bash
python week1_status_test.py
```

## 📁 Project Structure

```
ai-voice-booking/
├── app/
│   ├── database/          # MongoDB connection and models
│   ├── models/           # Pydantic models
│   ├── services/         # Business logic (CRM operations)
│   ├── voice/            # Speech processing (STT/TTS)
│   ├── nlp/              # Natural language processing
│   ├── scripts/          # Utility scripts
│   └── main.py           # FastAPI application
├── requirements.txt
├── run.py               # Server startup script
└── README.md
```

## 🎯 Current Status (Week 1 Complete)

- ✅ Project structure and FastAPI setup
- ✅ MongoDB integration with CRM data
- ✅ Basic API endpoints (arenas, players, bookings)
- ✅ Voice upload endpoint structure
- ✅ Database seeding and testing

## 🔮 Upcoming Features (Week 2+)

- 🎤 Voice processing integration (Whisper STT)
- 🔊 Text-to-speech responses (Coqui TTS)
- 🧠 Intent recognition and NLP
- 📅 Real-time booking workflow
- 🔔 SMS/Email notifications
- 📊 Admin dashboard

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋‍♂️ Contact

**Developer**: **MUAZ BIN GULFAM**  
**Email**: muazgulfam7890@gmail.com  
**Project Link**: [https://github.com/muazgulfam/Voice_Booking_CRM]

## 📊 Development Progress

- **Week 1**: ✅ Foundation (FastAPI + MongoDB + Basic Endpoints)
- **Week 2**: 🚧 Voice Processing (STT/TTS Integration)
- **Week 3**: 🔄 NLP & Booking Workflow
- **Week 4**: 🎨 Dashboard & Deployment

---

⭐ **Star this repo if you find it helpful!**