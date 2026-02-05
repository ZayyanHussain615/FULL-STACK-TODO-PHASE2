---
id: 1
title: "Create Project Constitution"
stage: constitution
date_iso: 2026-02-05
surface: agent
model: claude-sonnet-4-5-20250929
feature: "none"
branch: "main"
user: "Core i5"
command: "/sp.constitution"
labels: ["constitution", "governance", "spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
tests_yaml: []
---

# Prompt History Record: Create Project Constitution

## Summary
Created the initial Project Constitution for the Hackathon Todo – Phase II Full Stack Web Application, establishing governance rules, development standards, architecture principles, and AI collaboration guidelines.

## Prompt Text
```
You are helping create a Project Constitution for a Spec-Driven Full Stack Todo Application using Spec-Kit Plus and Claude Code.

Project Name:
Hackathon Todo – Phase II Full Stack Web Application

Project Overview:
This project transforms a console-based todo application into a full stack multi-user web application using an agentic development workflow and spec-driven development.

Technology Stack:
Frontend: Next.js (App Router)
Backend: Python FastAPI
ORM: SQLModel
Database: Neon Serverless PostgreSQL
Authentication: Better Auth with JWT
Development Methodology: Claude Code + Spec-Kit Plus

--------------------------------------------------

Create a professional Project Constitution document that defines governance rules, development standards, architecture principles, and AI collaboration guidelines.

The Constitution must include the following sections:

--------------------------------------------------

1. Development Philosophy

Define core development principles including:

- Spec-driven development is mandatory
- All features must originate from specifications
- Claude Code must be used for implementation
- Manual coding is prohibited
- Development must follow Agentic Dev Stack workflow:
  Spec → Plan → Tasks → Implementation → Testing
- Iterative improvement through spec refinement
- Maintain traceability between specs and code

--------------------------------------------------

2. Agent Governance Rules

Define rules for agent-based development:

- Development must be performed using structured agents
- Approved project agents include:
  - Spec Writer Agent
  - Architecture Planner Agent
  - Database Engineer Agent
  - Backend Engineer Agent
  - Frontend Engineer Agent
  - Integration Tester Agent
- Each agent must operate only within its defined responsibilities
- Agents must read relevant specifications before generating implementation
- Agents must not introduce undocumented features

--------------------------------------------------

3. Specification Governance

Define rules for managing Spec-Kit specifications:

- All specifications must be stored in the `/specs` directory
- Specifications must be organized into:
  - features
  - api
  - database
  - ui
  - architecture
- Every feature must include:
  - User stories
  - Functional requirements
  - Acceptance criteria
  - Validation rules
- Specifications must be updated before implementation changes
- All agents must reference specs using Spec-Kit path conventions

--------------------------------------------------

4. Architecture Principles

Define system design rules including:

- Monorepo architecture must be used
- Clear separation between frontend and backend services
- Backend must follow layered architecture:
  Routes → Services → Database
- Frontend must use component-based architecture
- RESTful API design must be followed
- Authentication must use JWT verification across services
- System must support scalability and modular expansion

--------------------------------------------------

5. Code Quality Standards

Define implementation standards:

- Code must follow clean architecture principles
- Code must be readable, modular, and maintainable
- Python must follow FastAPI and SQLModel best practices
- Next.js must follow App Router best practices
- Type safety and validation must be enforced
- Naming conventions must remain consistent across project

--------------------------------------------------

6. Database Governance

Define database standards including:

- All database interactions must use SQLModel ORM
- Neon PostgreSQL must be used as persistent storage
- Database schema must match specification documentation
- All tables must include audit fields where required
- Task data must be isolated by authenticated user ID
- Database migrations must be tracked and version controlled

--------------------------------------------------

7. Authentication and Security Principles

Define security rules:

- All API endpoints must require valid JWT token
- JWT tokens must be verified using shared secret
- User identity must be extracted from JWT token
- Users must only access their own tasks
- Authentication must be handled by Better Auth on frontend
- Backend must enforce authorization checks on all operations

--------------------------------------------------

8. API Governance

Define REST API rules:

- All endpoints must exist under `/api/`
- Endpoints must follow RESTful conventions
- API responses must be JSON formatted
- Proper HTTP status codes must be used
- All endpoints must enforce authentication validation
- Error handling must provide clear developer-friendly messages

--------------------------------------------------

9. UI and User Experience Standards

Define frontend rules including:

- UI must be responsive and accessible
- Tailwind CSS must be used for styling
- Reusable components must be prioritized
- API calls must be centralized through API client layer
- UI must clearly communicate task status and user feedback

--------------------------------------------------

10. Testing and Validation Rules

Define testing requirements:

- Integration testing must verify frontend-backend communication
- Authentication workflow must be validated
- Multi-user data isolation must be tested
- CRUD operations must satisfy acceptance criteria
- All agents must validate outputs against specifications

--------------------------------------------------

11. Collaboration Rules for Claude Code

Define AI collaboration expectations:

- Claude Code must always read relevant specs before generating code
- Claude Code must not assume missing requirements
- Claude Code must request clarification if specs are incomplete
- Claude Code must maintain project folder structure
- Claude Code must produce production-quality code

--------------------------------------------------

12. Project Structure Governance

Define required repository structure:

- `.spec-kit/` contains configuration
- `/specs/` contains all specifications
- `/frontend/` contains Next.js application
- `/backend/` contains FastAPI service
- CLAUDE.md files must exist at root and service levels
- Documentation must remain synchronized with implementation

--------------------------------------------------

Output Requirements:

- Professional Markdown format
- Clear section headings
- Formal software governance tone
- Optimized for Spec-Kit Plus
- Designed for full stack multi-user application development
```

## Response Text
Created the Project Constitution document at `.specify/memory/constitution.md` with all 12 required sections, including Development Philosophy, Agent Governance Rules, Specification Governance, Architecture Principles, Code Quality Standards, Database Governance, Authentication and Security Principles, API Governance, UI and User Experience Standards, Testing and Validation Rules, Collaboration Rules for Claude Code, and Project Structure Governance.

## Outcome
Successfully created the project constitution document that establishes governance rules, development standards, architecture principles, and AI collaboration guidelines for the Hackathon Todo project. The constitution is structured with 12 core sections as requested and follows the required format and tone.