from backend.tools.base.command_tool import CommandTool


class Github(CommandTool):
    def __init__(self, user: str | None = None):
        super().__init__(
            command_name='gh',
            user=user,
            doc_link='https://cli.github.com/manual/'
        )
        self.name = 'github'
        self.description = 'GitHub CLI tool using gh. See https://cli.github.com/manual/'
