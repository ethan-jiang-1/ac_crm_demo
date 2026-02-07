#!/usr/bin/env python3
"""Fix database permissions for crm_user."""

import subprocess
import sys

# Grant permissions SQL
GRANT_SQL = """
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO crm_user;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO crm_user;
GRANT CREATE ON SCHEMA public TO crm_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO crm_user;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO crm_user;
"""

def main():
    # Try to run as postgres superuser
    try:
        result = subprocess.run(
            ['psql', '-U', 'postgres', '-d', 'crm_dev', '-c', GRANT_SQL],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            print("✅ Permissions granted successfully")
        else:
            print(f"❌ Error: {result.stderr}")
            # Try with sudo
            result = subprocess.run(
                ['sudo', '-u', 'postgres', 'psql', '-d', 'crm_dev', '-c', GRANT_SQL],
                capture_output=True,
                text=True,
                timeout=30
            )
            if result.returncode == 0:
                print("✅ Permissions granted successfully (with sudo)")
            else:
                print(f"❌ Error with sudo: {result.stderr}")
    except Exception as e:
        print(f"❌ Failed to grant permissions: {e}")
        print("\nPlease run the following SQL manually as postgres user:")
        print(GRANT_SQL)

if __name__ == "__main__":
    main()
