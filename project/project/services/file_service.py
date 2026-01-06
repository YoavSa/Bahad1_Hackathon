import os
from app.models.file import FileRecord
from app.db.connection import get_db

FILES_DIR = "app/storage/files"

## FILE OPERATIONS ##

def save_file(file_bytes: bytes, name: str, uploader_id: str) -> FileRecord:
    file = FileRecord(name=name, uploader_id=uploader_id)

    os.makedirs(FILES_DIR, exist_ok=True)

    file_path = os.path.join(FILES_DIR, file.id)
    with open(file_path, "wb") as f:
        f.write(file_bytes)

    db = get_db()
    db.execute(
        """
        INSERT INTO files (id, name, path, uploader_id, uploaded_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (file.id, file.name, file_path, file.uploader_id, file.uploaded_at)
    )
    db.commit()

    return file


def delete_file(file_id: str):
    db = get_db()

    # 1. Fetch file path from DB
    row = db.execute(
        "SELECT path FROM files WHERE id = ?",
        (file_id,)
    ).fetchone()

    if not row:
        raise ValueError(f"File with id '{file_id}' does not exist")

    file_path = row[0]

    # 2. Delete file from filesystem (if exists)
    if os.path.exists(file_path):
        os.remove(file_path)

    # 3. Delete file record from DB
    # file_tags rows are deleted automatically (ON DELETE CASCADE)
    db.execute(
        "DELETE FROM files WHERE id = ?",
        (file_id,)
    )

    db.commit()



## TAG OPERATIONS ##

def get_tag_id(db, tag_name: str) -> str:
    row = db.execute(
        "SELECT id FROM tags WHERE name = ?",
        (tag_name,)
    ).fetchone()

    if not row:
        raise ValueError(f"Tag '{tag_name}' does not exist")

    return row[0]


def add_tag_to_file(file_id: str, tag_name: str):
    db = get_db()

    tag_id = get_tag_id(db, tag_name)

    db.execute(
        """
        INSERT OR IGNORE INTO file_tags (file_id, tag_id)
        VALUES (?, ?)
        """,
        (file_id, tag_id)
    )

    db.commit()


def remove_tag_from_file(file_id: str, tag_name: str):
    db = get_db()

    tag_id = get_tag_id(db, tag_name)

    db.execute(
        """
        DELETE FROM file_tags
        WHERE file_id = ? AND tag_id = ?
        """,
        (file_id, tag_id)
    )

    db.commit()

