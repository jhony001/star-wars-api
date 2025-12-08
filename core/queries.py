from .models import Character
from typing import List

def resolve_characters(root, info, name: str | None = None) -> List[Character]:
    qs = Character.objects.all()
    if name:
        qs = qs.filter(name__icontains=name)
    return qs
