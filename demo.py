import sqlite3

SCHEMA = """
CREATE TABLE documents(id INTEGER PRIMARY KEY, tenant TEXT, title TEXT, content TEXT);
CREATE TABLE grants(user_id TEXT, document_id INTEGER);
INSERT INTO documents VALUES
 (1, 'credit', 'Credit policy', 'payment approval'),
 (2, 'clinic', 'Clinic policy', 'payment review');
INSERT INTO grants VALUES ('alice', 1), ('bob', 2), ('alice', 2);
"""

def search(conn, identity, query):
    user, tenant = identity
    return conn.execute("""
        SELECT d.title FROM documents d WHERE d.tenant = ? AND instr(lower(d.content), lower(?)) > 0
        AND EXISTS (SELECT 1 FROM grants g WHERE g.document_id = d.id AND g.user_id = ?)
        ORDER BY d.id
    """, (tenant, query, user)).fetchall()

if __name__ == '__main__':
    with sqlite3.connect(':memory:') as db:
        db.executescript(SCHEMA)
        # Synthetic identities represent principals already authenticated by a trusted boundary.
        alice, bob = ('alice', 'credit'), ('bob', 'clinic')
        first, second = search(db, alice, 'payment'), search(db, bob, 'payment')
        print('Alice:', first, '| Bob:', second)
        assert first == [('Credit policy',)] and second == [('Clinic policy',)]
        db.execute("DELETE FROM grants WHERE user_id=? AND document_id=?", ('alice', 1))
        revoked = search(db, alice, 'payment')
        print('Alice after revocation:', revoked)
        assert revoked == [] and search(db, bob, 'payment') == second
        print('PASS: tenant isolation, document grants, and revocation')
