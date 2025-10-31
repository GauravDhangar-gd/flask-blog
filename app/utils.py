from slugify import slugify
import uuid

def make_slug(title):
    return slugify(title) + "-" + uuid.uuid4().hex[:8]
