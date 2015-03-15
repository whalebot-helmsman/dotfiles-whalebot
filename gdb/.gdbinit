python
import sys
import os
dotfiles_root   =   os.getenv('DOTFILES_DIR')
printers_dir    =   dotfiles_root + '/gdb/printers/python'
sys.path.insert(0, printers_dir)
from libstdcxx.v6.printers import register_libstdcxx_printers
register_libstdcxx_printers (None)
end
