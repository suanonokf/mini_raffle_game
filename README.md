# Tombola Project

A simple raffle system where players can participate in campaigns to win prizes.

## Technical Choices
- Backend: Python with Flask
- Database: SQLite
- Frontend: Not yet implemented

## Current Progress

### Backend
The backend is partially implemented and includes:
- Database Schema:
    - `campaigns`: Stores campaign information.
    - `prizes`: Stores prizes associated with campaigns, including stock and gain probability.
    - `players`: Stores participants, their associated campaign, and the prize won (if any).
- Features:
    - Database initialization and seeding with a default campaign ("YSB Game").
    - Endpoint `GET /campaigns/<id>`: Retrieves campaign and its available prizes.
    - Endpoint `POST /campaigns/<id>/play`: 
        - Validates player identity via phone number.
        - Checks if the player has already participated in the campaign.
        - Performs a random draw based on prize probabilities.
        - Updates prize stock and records the player's result upon winning.

## Pending Tasks
- Implement the daily participation limit (currently it is a strict one-time limit per campaign).
- Implement the campaign statistics endpoint (number of participations, gains, and remaining stock).
- Develop the frontend single-screen interface for players to enter details and play.
