class GroupFullException(Exception):
    def __init__(self, error_message, group_name):
        self.error_message = error_message
        self.group_name = group_name
    
    def __str__(self):
        return f'Группа {self.group_name} полная. {self.error_message}'   