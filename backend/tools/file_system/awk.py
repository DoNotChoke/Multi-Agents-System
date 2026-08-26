from backend.tools.base.command_tool import CommandTool


class Awk(CommandTool):
    def __init__(self, user: str | None = None):
        doc_link = 'https://www.gnu.org/software/gawk/manual/gawk.html'
        super().__init__(command_name='awk', user=user, doc_link=doc_link)
