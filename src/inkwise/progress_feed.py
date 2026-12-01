"""One database observation for identity, authorized job and cursor page."""

from sqlalchemy import BigInteger, and_, bindparam, cast, exists, func, or_, select
from sqlalchemy.dialects.postgresql import JSONB

from inkwise.database import Identity, Job, JobEvent
from inkwise.contracts import Role


def progress_feed_statement(dialect: str):
    """Build a reusable statement for one of the supported database engines."""
    if dialect == "sqlite":
        classrooms = func.json_each(Identity.classroom_ids).table_valued("value", "type")
        classroom_access = and_(
            func.json_type(Identity.classroom_ids) == "array",
            exists(
                select(1).select_from(classrooms)
                .where(classrooms.c.type == "text", classrooms.c.value == Job.classroom_id)
                .correlate(Identity, Job)
            ),
        )
    elif dialect == "postgresql":
        classrooms = cast(Identity.classroom_ids, JSONB)
        classroom_access = and_(
            func.jsonb_typeof(classrooms) == "array",
            classrooms.contains(func.jsonb_build_array(Job.classroom_id)),
        )
    else:
        return None

    return (
        select(
            Identity.role.label("identity_role"), Job.id.label("visible_job"),
            JobEvent.id, JobEvent.event, JobEvent.job_version, JobEvent.created_at,
        )
        .select_from(Identity)
        .outerjoin(Job, and_(
            Job.id == bindparam("feed_job"),
            Job.tenant_id == Identity.tenant_id,
            or_(Identity.role == Role.ADMIN.value, classroom_access),
        ))
        .outerjoin(JobEvent, and_(
            JobEvent.job_id == Job.id,
            JobEvent.tenant_id == Identity.tenant_id,
            JobEvent.id > cast(bindparam("feed_cursor"), BigInteger),
        ))
        .where(Identity.token_hash == bindparam("feed_token"), Identity.active.is_(True))
        .order_by(JobEvent.id)
        .limit(bindparam("feed_limit"))
    )
