import hashlib
from sqlalchemy import Column, String, Integer, ForeignKey, Text, Boolean, Table
from sqlalchemy.orm import relationship
from app.database import Base

class DocumentNode(Base):
    __tablename__ = "document_nodes"

    id = Column(String, primary_key=True, index=True) # UUID or structured clean string
    version = Column(Integer, primary_key=True)      # Composite key to handle v1 vs v2
    logical_id = Column(String, index=True)          # Tracks the same section across versions
    heading = Column(String, nullable=False)
    level = Column(Integer, nullable=False)          # Level hierarchy depth (1, 2, 3, etc.)
    body_text = Column(Text, default="")
    path = Column(String, nullable=False)            # e.g., "1/1.2" or "2/2.1/2.1.1.1"
    content_hash = Column(String, nullable=False)
    parent_id = Column(String, nullable=True)
    
    def generate_hash(self):
        normalized = f"{self.heading.strip()}|{self.body_text.strip()}"
        return hashlib.sha256(normalized.encode('utf-8')).hexdigest()

class Selection(Base):
    __tablename__ = "selections"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    version_pinned = Column(Integer, nullable=False)

class SelectionNodeMapping(Base):
    __tablename__ = "selection_node_mappings"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    selection_id = Column(String, ForeignKey("selections.id"))
    node_id = Column(String)
    node_version = Column(Integer)
    captured_content_hash = Column(String, nullable=False) # Snapshot hash for staleness verification