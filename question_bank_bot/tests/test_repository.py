import pytest

pytestmark = pytest.mark.asyncio


async def test_subject_chapter_topic_question_hierarchy(repo):
    subject_id = await repo.add_subject("Math")
    chapter_id = await repo.add_chapter(subject_id, "Algebra")
    topic_id = await repo.add_topic(chapter_id, "Linear equations")
    question_id = await repo.add_question(topic_id, "q.pdf", "/tmp/q.pdf", "q.pdf", 123)

    assert question_id is not None
    path = await repo.get_topic_path(topic_id)
    assert (path["subject_name"], path["chapter_name"], path["topic_name"]) == (
        "Math",
        "Algebra",
        "Linear equations",
    )
    assert await repo.count_questions(topic_id) == 1


async def test_duplicate_subject_names_are_rejected_case_insensitively(repo):
    assert await repo.add_subject("Physics") is not None
    assert await repo.add_subject("physics") is None
    assert await repo.count_subjects() == 1


async def test_deleting_subject_cascades(repo):
    subject_id = await repo.add_subject("Chemistry")
    chapter_id = await repo.add_chapter(subject_id, "Organic")
    topic_id = await repo.add_topic(chapter_id, "Alkanes")
    await repo.add_question(topic_id, "a.pdf", "/tmp/a.pdf")

    await repo.delete_subject(subject_id)

    assert await repo.get_chapter(chapter_id) is None
    assert await repo.get_topic(topic_id) is None
    assert await repo.count_questions(topic_id) == 0


async def test_admins(repo):
    assert not await repo.is_admin(42)
    await repo.add_admin(42)
    assert await repo.is_admin(42)
