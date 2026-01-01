"""Главный модуль приложения для генерации Terraform файлов из Structurizr JSON."""

import os
import sys
from pathlib import Path
from typing import Dict

# Добавляем текущую директорию в путь для импорта модулей
sys.path.insert(0, str(Path(__file__).parent))

from parser import load_workspace, get_deployment_nodes
from generator import generate_terraform_files


def get_env_variables() -> Dict[str, str]:
    required_vars = [
        'yandex_token',
        'cloud_id',
        'folder_id',
        'zone',
        'deploymentEnvironment'
    ]
    
    env_vars = {}
    missing_vars = []
    
    for var_name in required_vars:
        value = os.getenv(var_name)
        if value is None:
            missing_vars.append(var_name)
        else:
            env_vars[var_name] = value
    
    if missing_vars:
        raise ValueError(
            f"Отсутствуют обязательные переменные окружения: {', '.join(missing_vars)}"
        )
    
    return env_vars


def main():
    """Главная функция приложения."""
    try:
        # Получаем переменные окружения
        env_vars = get_env_variables()
        deployment_environment = env_vars['deploymentEnvironment']
        
        # Определяем пути
        base_dir = Path(__file__).parent.parent
        input_file = base_dir / 'input' / 'workspace.json'
        output_dir = base_dir / 'output'
        
        # Проверяем наличие входного файла
        if not input_file.exists():
            raise FileNotFoundError(f"Входной файл не найден: {input_file}")
        
        # Загружаем workspace
        print(f"Чтение файла: {input_file}")
        workspace = load_workspace(str(input_file))
        
        # Извлекаем deployment nodes для указанного окружения
        print(f"Фильтрация по окружению: {deployment_environment}")
        deployment_nodes = get_deployment_nodes(workspace, deployment_environment)
        
        if not deployment_nodes:
            raise ValueError(
                f"Не найдено deployment nodes для окружения: {deployment_environment}"
            )
        
        print(f"Найдено deployment nodes: {len(deployment_nodes)}")
        
        # Генерируем Terraform файлы
        print(f"Генерация Terraform файлов в директорию: {output_dir}")
        generate_terraform_files(deployment_nodes, env_vars, output_dir)
        
        print("Генерация завершена успешно!")
        
    except Exception as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
