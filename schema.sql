CREATE TABLE organizations (
  org_id TEXT PRIMARY KEY,
  name TEXT,
  domain TEXT
);

CREATE TABLE teams (
  team_id TEXT PRIMARY KEY,
  org_id TEXT,
  name TEXT,
  FOREIGN KEY (org_id) REFERENCES organizations(org_id)
);

CREATE TABLE users (
  user_id TEXT PRIMARY KEY,
  org_id TEXT,
  name TEXT,
  email TEXT,
  role TEXT,
  FOREIGN KEY (org_id) REFERENCES organizations(org_id)
);

CREATE TABLE team_memberships (
  team_id TEXT,
  user_id TEXT,
  PRIMARY KEY (team_id, user_id)
);

CREATE TABLE projects (
  project_id TEXT PRIMARY KEY,
  team_id TEXT,
  name TEXT,
  type TEXT
);

CREATE TABLE sections (
  section_id TEXT PRIMARY KEY,
  project_id TEXT,
  name TEXT
);

CREATE TABLE tasks (
  task_id TEXT PRIMARY KEY,
  project_id TEXT,
  section_id TEXT,
  assignee_id TEXT,
  name TEXT,
  description TEXT,
  due_date DATE,
  created_at TIMESTAMP,
  completed BOOLEAN,
  completed_at TIMESTAMP
);

CREATE TABLE comments (
  comment_id TEXT PRIMARY KEY,
  task_id TEXT,
  user_id TEXT,
  content TEXT,
  created_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS subtasks (
  subtask_id TEXT PRIMARY KEY,
  task_id TEXT,
  name TEXT,
  completed BOOLEAN,
  FOREIGN KEY (task_id) REFERENCES tasks(task_id)
);

CREATE TABLE IF NOT EXISTS tags (
  tag_id TEXT PRIMARY KEY,
  name TEXT
);

CREATE TABLE IF NOT EXISTS task_tags (
  task_id TEXT,
  tag_id TEXT,
  PRIMARY KEY (task_id, tag_id),
  FOREIGN KEY (task_id) REFERENCES tasks(task_id),
  FOREIGN KEY (tag_id) REFERENCES tags(tag_id)
);

CREATE TABLE IF NOT EXISTS custom_fields (
  field_id TEXT PRIMARY KEY,
  name TEXT,
  field_type TEXT
);

CREATE TABLE IF NOT EXISTS custom_field_values (
  field_id TEXT,
  task_id TEXT,
  value TEXT,
  PRIMARY KEY (field_id, task_id),
  FOREIGN KEY (field_id) REFERENCES custom_fields(field_id),
  FOREIGN KEY (task_id) REFERENCES tasks(task_id)
);
