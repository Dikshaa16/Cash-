from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from ..core.database import Base

class FamilyMember(Base):
    __tablename__ = "family_members"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # Owner
    
    member_email = Column(String, nullable=False)
    member_name = Column(String, nullable=False)
    role = Column(String, default="member")  # admin, member, viewer
    
    # Permissions
    can_add_transaction = Column(Boolean, default=True)
    can_edit_transaction = Column(Boolean, default=False)
    can_delete_transaction = Column(Boolean, default=False)
    can_view_analytics = Column(Boolean, default=True)
    can_manage_budget = Column(Boolean, default=False)
    
    is_active = Column(Boolean, default=True)
    invited_at = Column(DateTime, default=datetime.utcnow)
    joined_at = Column(DateTime)
    
    # Relationships
    user = relationship("User", back_populates="family_members")
