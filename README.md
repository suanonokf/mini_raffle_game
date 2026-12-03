# Tombola Project

A simple raffle system where players can participate in campaigns to win prizes.

## Technical Choices
- Backend: Python with Flask
- Database: SQLite
- Frontend: React (TypeScript)

## How to Run
To start the project, run the following commands in two separate terminals:

**Backend:**
```bash
python -m backend.endpoints
```

**Frontend:**
```bash
npm start
```

### Backend
The backend is fully implemented and includes:
- Database Schema:
    - `campaigns`: Stores campaign information.
    - `prizes`: Stores prizes associated with campaigns, including stock and gain probability.
    - `players`: Stores participants, their associated campaign, and the prize won (if any).
- Features:
    - Database initialization and seeding with a default campaign ("YSB Game") in the pre-filled "YSB" database.
    - Endpoint `GET /campaigns/<id>`: Retrieves campaign and its available prizes.

        - Validates player identity via phone number.
        - Checks if the player has already participated in the campaign.
        - Performs a random draw based on prize probabilities.
        - Updates prize stock and records the player's result upon winning.
    - Endpoint `GET /campaigns/<id>/stats`: Provides real-time stats on participations and remaining stock.

### Frontend
A responsive single-screen React application that includes:
- Dynamic campaign title fetched from the backend.
- Live prize banner showing available lots and remaining stock.
- User participation form (Name, Phone Number).
- Real-time result feedback (Win/Loss/Already played).
- Modern UI with a blue-green and blue-violet color palette.

## Future Roadmap

To further enhance the platform, the following features are planned for future development:
- **Administrative Suite**:
    - Secure administrator account creation and authentication.
    - Management endpoints to create and configure new campaigns.
    - Tools for administrators to populate and manage prize inventories.
- **Security & Access**:
    - Integration of third-party authentication (OAuth2/OpenID Connect) for secure user and admin authorization.
- **Frontend Enhancements**:
    - Implementation of strict input validation for phone numbers to prevent non-numeric characters.


