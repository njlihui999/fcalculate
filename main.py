import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton, 
                            QLabel, QVBoxLayout, QHBoxLayout, QWidget, 
                            QFileDialog, QTextEdit, QGroupBox)
from PyQt5.QtCore import Qt
#dev modify
class CodeLineCounter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
    #test func dev
    #test bugfix
    #test bugfix2
    #main 
    def init_ui(self):
        # 设置窗口标题和大小
        self.setWindowTitle('代码行统计工具')
        self.setGeometry(100, 100, 800, 600)
        
        # 创建主布局
        main_layout = QVBoxLayout()
        
        # 创建文件选择区域
        file_select_layout = QHBoxLayout()
        
        self.file_path_label = QLabel('未选择文件', self)
        self.file_path_label.setWordWrap(True)
        
        self.select_btn = QPushButton('选择文件', self)
        self.select_btn.clicked.connect(self.select_file)
        
        self.count_btn = QPushButton('统计行数', self)
        self.count_btn.clicked.connect(self.count_lines)
        self.count_btn.setEnabled(False)  # 初始禁用
        
        file_select_layout.addWidget(self.file_path_label, 7)
        file_select_layout.addWidget(self.select_btn, 1)
        file_select_layout.addWidget(self.count_btn, 1)
        
        # 创建统计结果区域
        result_group = QGroupBox('统计结果')
        result_layout = QVBoxLayout()
        
        self.result_text = QTextEdit()
        self.result_text.setReadOnly(True)
        result_layout.addWidget(self.result_text)
        result_group.setLayout(result_layout)
        
        # 创建文件内容预览区域
        preview_group = QGroupBox('文件内容预览')
        preview_layout = QVBoxLayout()
        
        self.preview_text = QTextEdit()
        self.preview_text.setReadOnly(True)
        preview_layout.addWidget(self.preview_text)
        preview_group.setLayout(preview_layout)
        
        # 添加所有组件到主布局
        main_layout.addLayout(file_select_layout)
        main_layout.addWidget(result_group, 1)
        main_layout.addWidget(preview_group, 2)
        
        # 设置中心部件
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)
        
        # 存储选中的文件路径
        self.file_path = None
        
    def select_file(self):
        """选择文件并显示路径和预览内容"""
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择代码文件", "", 
            "所有文件 (*);;Python文件 (*.py);;C/C++文件 (*.c *.cpp *.h);;Java文件 (*.java)",
            options=options
        )
        
        if file_path:
            self.file_path = file_path
            self.file_path_label.setText(f'选中文件: {file_path}')
            self.count_btn.setEnabled(True)
            
            # 预览文件内容（最多显示50行）
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                    preview_lines = lines[:50]  # 只预览前50行
                    self.preview_text.setText(''.join(preview_lines))
                    if len(lines) > 50:
                        self.preview_text.append('\n... 内容过长，仅显示前50行 ...')
            except Exception as e:
                self.preview_text.setText(f'无法预览文件内容: {str(e)}')
    
    def count_lines(self):
        """统计文件的代码行数、空行数和注释行数"""
        if not self.file_path:
            return
            
        total_lines = 0
        code_lines = 0
        empty_lines = 0
        comment_lines = 0
        in_block_comment = False  # 用于处理块注释
        
        try:
            with open(self.file_path, 'r', encoding='utf-8', errors='ignore') as f:
                for line in f:
                    total_lines += 1
                    stripped_line = line.strip()
                    
                    # 判断空行
                    if not stripped_line:
                        empty_lines += 1
                        continue
                    
                    # 处理块注释 (/* ... */)
                    if '/*' in stripped_line and '*/' in stripped_line:
                        comment_lines += 1
                        continue
                    if '/*' in stripped_line:
                        in_block_comment = True
                        comment_lines += 1
                        continue
                    if '*/' in stripped_line:
                        in_block_comment = False
                        comment_lines += 1
                        continue
                    if in_block_comment:
                        comment_lines += 1
                        continue
                    
                   # 处理单行注释
                    # Python使用#，C++/Java等使用//
                    if stripped_line.startswith('#') or stripped_line.startswith('//'):
                        comment_lines += 1
                    else:
                        code_lines += 1
            
            # 显示统计结果
            result = (f"文件路径: {self.file_path}\n\n"
                      f"总行数: {total_lines}\n"
                      f"代码行数: {code_lines}\n"
                      f"空行数: {empty_lines}\n"
                      f"注释行数: {comment_lines}\n\n"
                      f"代码占比: {code_lines/total_lines*100:.2f}%")
            self.result_text.setText(result)
            
        except Exception as e:
            self.result_text.setText(f'统计失败: {str(e)}')

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CodeLineCounter()
    window.show()
    sys.exit(app.exec_())