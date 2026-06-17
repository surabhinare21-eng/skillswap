# Skill Swap Platform

## Overview

Skill Swap Platform is an Odoo-based application that enables users to exchange skills with one another. Users can create profiles, list skills they offer, search for skills they want to learn, and send skill swap requests to other users.

The platform promotes collaborative learning by allowing individuals to trade knowledge and expertise instead of purchasing services.

---

## Features

### User Features
- Create and manage profiles
- Add skills offered and skills wanted
- Set availability
- Make profile public or private
- Search users by skill
- Send, accept, reject, or cancel swap requests
- View pending and completed swaps
- Rate and provide feedback after a swap

### Admin Features
- Moderate inappropriate skill descriptions
- Ban users violating policies
- Monitor swap requests and platform activity
- Send platform-wide announcements
- Generate activity and feedback reports

---

## Technology Stack

- **Backend:** Odoo 18, Python
- **Database:** PostgreSQL
- **Frontend:** Odoo XML Views
- **Environment:** Ubuntu (WSL)

---

## Project Structure

```text
skill_swap_platform/
├── models/
├── views/
├── security/
├── __init__.py
└── __manifest__.py 
