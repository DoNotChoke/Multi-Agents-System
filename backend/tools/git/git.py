from backend.tools.base.command_tool import CommandTool


class Git(CommandTool):
    def __init__(self, user: str | None = None):
        super().__init__(
            command_name='git',
            user=user,
            doc_link='https://git-scm.com/docs'
        )
        self.name = 'git'
        self.description = 'Git command-line tool. See https://git-scm.com/docs'
