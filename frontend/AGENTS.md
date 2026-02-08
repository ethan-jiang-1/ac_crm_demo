# Frontend Agent Notes

## Quick Commands
- Install deps: `npm install`
- Run dev server: `npm run dev`
- Run tests: `npm run test`
- Lint + type-check: `npm run lint && npm run type-check`

## Local Conventions
- React/TypeScript with 2-space indentation.
- Components: `PascalCase`; pages grouped by feature under `frontend/src/pages/`.
- API base already includes `/api/v1` in `frontend/src/services/api.ts`; do not duplicate.
