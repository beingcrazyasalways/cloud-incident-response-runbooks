# Runbooks

## Vercel deployment or runtime failure
1. Identify the deployment ID, environment and commit.
2. Read the first build/runtime error; ignore repeated follow-on errors until the first cause is clear.
3. Compare environment variable names between Preview and Production.
4. Check function logs for timeout, memory and downstream dependency errors.
5. Roll back or redeploy only after recording the failing deployment evidence.

## Neon Postgres connection issue
1. Check database status and recent compute/scaling events.
2. Confirm the app uses the correct `DATABASE_URL` name for that environment.
3. Look for connection saturation, idle-in-transaction sessions and long queries.
4. Verify SSL mode and region latency.
5. Escalate with timestamps, error text and connection counts; never paste the connection string.

## GitHub Pages site not updating
1. Confirm the latest commit reached the publishing branch.
2. Check Pages build status and custom domain DNS.
3. Hard-refresh and compare asset hashes to rule out stale cache.
4. Verify CNAME/HTTPS settings after any domain change.

## Resend email not delivered
1. Confirm the sender domain is verified and DNS records are present.
2. Check whether the account is still using a sandbox sender with recipient restrictions.
3. Inspect bounce/suppression status and message ID.
4. Verify SPF/DKIM alignment before changing templates.

## Upstash Redis rate-limit issue
1. Identify which route/user/IP is being limited.
2. Check whether retries are amplifying request volume.
3. Confirm the limiter window and threshold match the product intent.
4. Fail safe: protect paid/expensive routes first, keep read-only paths available where possible.

## Escalation packet
- Impact and scope
- First-seen timestamp with timezone
- Exact error/status and affected route/resource
- Health-check result
- Recent deploy/config/DNS change
- Checks performed and results
- Suspected layer and requested owner/action
