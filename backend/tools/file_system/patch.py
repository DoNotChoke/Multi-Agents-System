from backend.tools.base.command_tool import CommandTool


class Patch(CommandTool):
    def __init__(self, user: str | None = None):
        doc_link = 'https://www.gnu.org/software/diffutils/manual/html_node/patch-Invocation.html'
        super().__init__(command_name='patch', user=user, doc_link=doc_link)
