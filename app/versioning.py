from sqlalchemy.orm import Session
from app.models import DocumentNode

def reconcile_document_versions(db: Session, incoming_nodes: list[DocumentNode], target_version: int):
    """
    Compares incoming nodes against previous versions using structural path matching.
    Preserves logical_id identity and isolates drift metrics.
    """
    for incoming_node in incoming_nodes:
        # Seek previous occurrences of the exact same structural address path
        previous_node = db.query(DocumentNode).filter(
            DocumentNode.path == incoming_node.path,
            DocumentNode.version < target_version
        ).order_by(DocumentNode.version.desc()).first()

        if previous_node:
            # Map structural identity forward across versions
            incoming_node.logical_id = previous_node.logical_id
        else:
            # Generate a clean logical identifier for completely new structure layout paths
            incoming_node.logical_id = f"logical_{incoming_node.path}"

        db.add(incoming_node)
    
    db.commit()

def calculate_node_diff(v1_node: DocumentNode, v2_node: DocumentNode) -> dict:
    """
    Generates a clear diff breakdown when content modifications occur.
    """
    if v1_node.content_hash == v2_node.content_hash:
        return {"changed": False, "summary": "Identical structural content."}
        
    return {
        "changed": True,
        "summary": "Textual mutation detected.",
        "diff": {
            "heading_changed": v1_node.heading != v2_node.heading,
            "v1_text": v1_node.body_text,
            "v2_text": v2_node.body_text
        }
    }