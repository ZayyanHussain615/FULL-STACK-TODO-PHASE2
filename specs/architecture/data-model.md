# Data Model: Frontend Todo Application

## User Entity
- **id**: string (unique identifier)
- **name**: string (user's display name)
- **email**: string (user's email address, unique)
- **createdAt**: Date (timestamp of account creation)
- **updatedAt**: Date (timestamp of last update)

## Task Entity
- **id**: string (unique identifier)
- **title**: string (task title, required)
- **description**: string (task description, optional)
- **completed**: boolean (completion status, default: false)
- **userId**: string (foreign key to user who owns the task)
- **createdAt**: Date (timestamp of task creation)
- **updatedAt**: Date (timestamp of last update)

## Session Entity (Authentication)
- **token**: string (JWT token)
- **expiresAt**: Date (token expiration timestamp)
- **userId**: string (reference to authenticated user)
- **lastAccessed**: Date (last time session was used)

## Validation Rules
- User.email: Must be valid email format
- User.name: Minimum 2 characters
- Task.title: Minimum 1 character, maximum 255 characters
- Task.description: Maximum 1000 characters
- Task.userId: Must reference an existing user
- Task.completed: Boolean value only

## State Transitions
- Task completion: completed property can toggle between true/false
- User session: active/inactive based on token validity
- Task lifecycle: exists from creation until deletion