class OldPrinter:
    def print_text(self, text):
        print("Printing:", text)


class PrinterAdapter:
    def __init__(self, old_printer):
        self.old_printer = old_printer

    def print(self, text):
        self.old_printer.print_text(text)


printer = PrinterAdapter(OldPrinter())
printer.print("Hello!")
