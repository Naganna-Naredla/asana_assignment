import sqlite3
import uuid
import random
import os
from faker import Faker
from datetime import timedelta

fake = Faker()

# Ensure output folder exists
os.makedirs("output", exist_ok=True)

# Connect to SQLite DB
conn = sqlite3.connect("output/asana_simulation.sqlite")
cur = conn.cursor()

# Load schema
with open("schema.sql") as f:
    cur.executescript(f.read())

# ---------- ORGANIZATION ----------
org_id = "ORG_ACME"
cur.execute("INSERT INTO organizations VALUES (?, ?, ?)", (org_id, "Acme SaaS", "acme.com"))

# ---------- TEAMS ----------
teams = {}
for t in ["Engineering", "Marketing", "Operations"]:
    tid = f"TEAM_{t.upper()}"
    teams[t] = tid
    cur.execute("INSERT INTO teams VALUES (?, ?, ?)", (tid, org_id, t))

# ---------- USERS ----------
users = []
NUM_USERS = 550

for i in range(1, NUM_USERS + 1):
    uid = f"EMP{i:07d}"
    users.append(uid)

    cur.execute("INSERT INTO users VALUES (?, ?, ?, ?, ?)", (
        uid,
        org_id,
        fake.name(),
        f"user{i}@acme.com",
        random.choice(["Engineer", "Manager", "Marketer"])
    ))

    cur.execute("INSERT INTO team_memberships VALUES (?, ?)", (random.choice(list(teams.values())), uid))

# ---------- PROJECTS ----------
projects = []
for team in teams.values():
    for i in range(1, 4):
        pid = f"PROJ_{team}_{i}"
        projects.append(pid)
        cur.execute("INSERT INTO projects VALUES (?, ?, ?, ?)", (
            pid,
            team,
            fake.bs().title(),
            random.choice(["Sprint", "Campaign", "Ops"])
        ))

# ---------- SECTIONS ----------
sections = []
for pid in projects:
    for s in ["To Do", "In Progress", "Done"]:
        sid = f"SEC_{pid}_{s.replace(' ', '').upper()}"
        sections.append((sid, pid))
        cur.execute("INSERT INTO sections VALUES (?, ?, ?)", (sid, pid, s))

# ---------- TASKS ----------
for pid in projects:
    sec = [s for s in sections if s[1] == pid]

    for i in range(1, 21):
        task_id = f"TASK_{pid}_{i}"
        created = fake.date_time_this_year()
        completed = random.random() < 0.7
        completed_at = created + timedelta(days=random.randint(1, 14)) if completed else None

        cur.execute("INSERT INTO tasks VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (
            task_id,
            pid,
            random.choice(sec)[0],
            random.choice(users),
            fake.sentence(6),
            fake.text(150),
            fake.date_between(start_date="+1d", end_date="+60d"),
            created,
            completed,
            completed_at
        ))

# ---------- TAGS ----------
tags = []
for name in ["urgent", "backend", "frontend", "design", "marketing"]:
    tid = f"TAG_{name.upper()}"
    tags.append(tid)
    cur.execute("INSERT INTO tags VALUES (?, ?)", (tid, name))

# ---------- SUBTASKS ----------
cur.execute("SELECT task_id FROM tasks")
task_ids = [row[0] for row in cur.fetchall()]

for t in task_ids[:50]:  # only add for some tasks
    sid = f"SUB_{t}"
    cur.execute("INSERT INTO subtasks VALUES (?, ?, ?, ?)", (
        sid, t, fake.sentence(4), random.random() < 0.8
    ))

# ---------- CUSTOM FIELDS ----------
fields = [("CF_PRIORITY", "Priority", "enum"), ("CF_EFFORT", "Effort", "number")]
for fid, name, ftype in fields:
    cur.execute("INSERT INTO custom_fields VALUES (?, ?, ?)", (fid, name, ftype))

for t in task_ids[:100]:
    cur.execute("INSERT INTO custom_field_values VALUES (?, ?, ?)", ("CF_PRIORITY", t, random.choice(["Low", "Medium", "High"])))
    cur.execute("INSERT INTO custom_field_values VALUES (?, ?, ?)", ("CF_EFFORT", t, str(random.randint(1, 8))))

# ---------- TASK-TAG ASSOCIATIONS ----------
for t in task_ids[:100]:
    cur.execute("INSERT INTO task_tags VALUES (?, ?)", (t, random.choice(tags)))


# ---------- FINALIZE ----------
conn.commit()
conn.close()

print("✅ Done! Database created at output/asana_simulation.sqlite")