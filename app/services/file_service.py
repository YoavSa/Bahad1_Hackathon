import os
from uuid import uuid4
from app.models.file import FileRecord
from app.db.connection import get_db
from datetime import datetime

FILES_DIR = "app/storage/files"

## FILE OPERATIONS ##

def add_file(file_bytes: bytes, original_name: str, uploader_id: str, tags: list[str]) -> FileRecord:
    """
    Add a file to the system: save to disk, add metadata to DB, assign tags.
    
    Args:
        file_bytes: Raw bytes of the uploaded file
        original_name: Name given by the user
        uploader_id: ID of the uploader
        tags: List of tag names to assign to this file (must exist in tags table)
    
    Returns:
        FileRecord object representing the newly added file
    """
    db = get_db()

    # 1 Create file record
    file = FileRecord(
        id=str(uuid4()),  # unique ID, will be filename on disk
        name=original_name,
        uploader_id=uploader_id,
        uploaded_at=datetime.utcnow()
    )

    # 2 Save bytes to disk
    os.makedirs(FILES_DIR, exist_ok=True)
    file_path = os.path.join(FILES_DIR, file.id)
    with open(file_path, "wb") as f:
        f.write(file_bytes)

    # 3 Insert file metadata into DB
    db.execute(
        """
        INSERT INTO files (id, name, path, uploader_id, uploaded_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (file.id, file.name, file_path, file.uploader_id, file.uploaded_at)
    )

    # 4 Add tags to file
    for tag_name in tags:
        # Fetch tag ID
        row = db.execute("SELECT id FROM tags WHERE name = ?", (tag_name,)).fetchone()
        if row:
            tag_id = row[0]
            # Link file to tag
            db.execute(
                "INSERT OR IGNORE INTO file_tags (file_id, tag_id) VALUES (?, ?)",
                (file.id, tag_id)
            )
        else:
            # Tag doesn't exist; ignore or log
            print(f"Warning: Tag '{tag_name}' does not exist. Skipped.")

    # 5 Commit all DB changes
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


def add_tag_to_system(tag_name: str):
    """
    Add a tag to the system if it doesn't already exist.
    
    Args:
        tag_name: Name of the tag to add
    """
    db = get_db()
    db.execute(
        "INSERT OR IGNORE INTO tags (id, name) VALUES (?, ?)",
        (str(uuid4()), tag_name)
    )
    db.commit()
    print(f"Tag '{tag_name}' added to the system.")


def remove_tag_from_system(tag_name: str):
    """
    Remove a tag from the system.
    Also removes the tag from all files it was associated with.
    
    Args:
        tag_name: Name of the tag to remove
    """
    db = get_db()
    
    # Fetch the tag ID
    row = db.execute("SELECT id FROM tags WHERE name = ?", (tag_name,)).fetchone()
    if not row:
        print(f"Tag '{tag_name}' does not exist.")
        return
    
    tag_id = row[0]
    
    # Remove all associations in file_tags
    db.execute("DELETE FROM file_tags WHERE tag_id = ?", (tag_id,))
    
    # Remove the tag itself
    db.execute("DELETE FROM tags WHERE id = ?", (tag_id,))
    db.commit()
    
    print(f"Tag '{tag_name}' removed from the system and unlinked from all files.")

