"""Модуль для загрузки и работы с Jinja2 шаблонами."""

import os
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from typing import Dict, Any


def get_template_dir() -> Path:
    base_dir = Path(__file__).parent.parent
    template_dir = base_dir / 'jinja'
    return template_dir


def create_jinja_env(template_dir: Path) -> Environment:
    import json as json_module
    
    def to_terraform_bool(value):
        return 'true' if value else 'false'
    
    def to_json(value):
        return json_module.dumps(value)
    
    env = Environment(
        loader=FileSystemLoader(str(template_dir)),
        autoescape=select_autoescape(['html', 'xml']),
        trim_blocks=True,
        lstrip_blocks=True
    )
    env.filters['terraform_bool'] = to_terraform_bool
    env.filters['tojson'] = to_json
    return env


def render_template(template_name: str, context: Dict[str, Any]) -> str:
    template_dir = get_template_dir()
    
    # Создаем директорию если её нет
    template_dir.mkdir(parents=True, exist_ok=True)
    
    env = create_jinja_env(template_dir)
    
    try:
        template = env.get_template(template_name)
        return template.render(**context)
    except Exception as e:
        raise RuntimeError(f"Ошибка при рендеринге шаблона {template_name}: {e}")

