-- 1. Enable the pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- 2. Create a table with a vector(3) column
DROP TABLE IF EXISTS items;
CREATE TABLE items (
    id SERIAL PRIMARY KEY,
    label TEXT,
    embedding vector(3)
);

-- 3. Insert 4 rows
INSERT INTO items (label, embedding) VALUES
    ('Item A', '[1, 2, 3]'),
    ('Item B', '[1, 2, 4]'),
    ('Item C', '[5, 5, 5]'),
    ('Item D', '[0, 0, 0]');

-- 4. Find the nearest row to [1, 2, 3] using the <-> distance operator
SELECT 
    id, 
    label, 
    embedding, 
    embedding <-> '[1, 2, 3]' AS distance
FROM items
ORDER BY distance ASC
LIMIT 1;
