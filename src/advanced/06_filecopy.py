from functools import wraps


def copyfile(src, dst):
    """
    copy files from src to dst
    :param src:
    :param dst:
    :return:
    """



def validate_types(**type_map):
    """验证参数类型"""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 绑定参数名和值
            bound_args = func.__annotations__
            for arg_name, arg_value in kwargs.items():
                if arg_name in type_map:
                    expected_type = type_map[arg_name]
                    if not isinstance(arg_value, expected_type):
                        raise TypeError(f'{arg_name} 应为 {expected_type}')
            return func(*args, **kwargs)
        return wrapper
    return decorator

@validate_types(name=str, age=int)
def register(name, age):
    print(f'注册: {name}, {age}岁')

register('张三', 25)   # 正常
register('李四', '20')  # 抛出 TypeError