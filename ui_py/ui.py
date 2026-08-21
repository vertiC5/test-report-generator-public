# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'v2RqPMHG.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QButtonGroup, QCheckBox,
    QComboBox, QFormLayout, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QPlainTextEdit,
    QPushButton, QRadioButton, QSizePolicy, QSpacerItem,
    QSpinBox, QStackedWidget, QStatusBar, QTabWidget,
    QTableWidget, QTableWidgetItem, QToolBar, QVBoxLayout,
    QWidget)

from drop_label import DropLabel

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setEnabled(True)
        MainWindow.resize(700, 650)
        MainWindow.setMinimumSize(QSize(700, 650))
        MainWindow.setMaximumSize(QSize(850, 16777215))
        font = QFont()
        font.setPointSize(11)
        MainWindow.setFont(font)
        self.actionCommit = QAction(MainWindow)
        self.actionCommit.setObjectName(u"actionCommit")
        self.actionCommit.setCheckable(False)
        self.actionCommit.setChecked(False)
        icon = QIcon(QIcon.fromTheme(u"go-up"))
        self.actionCommit.setIcon(icon)
        self.actionCommit.setMenuRole(QAction.MenuRole.NoRole)
        self.actionReset = QAction(MainWindow)
        self.actionReset.setObjectName(u"actionReset")
        icon1 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.SystemReboot))
        self.actionReset.setIcon(icon1)
        self.actionReset.setMenuRole(QAction.MenuRole.NoRole)
        self.actionLoad = QAction(MainWindow)
        self.actionLoad.setObjectName(u"actionLoad")
        icon2 = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.DocumentOpen))
        self.actionLoad.setIcon(icon2)
        self.actionLoad.setMenuRole(QAction.MenuRole.NoRole)
        self.actionSettings = QAction(MainWindow)
        self.actionSettings.setObjectName(u"actionSettings")
        icon3 = QIcon(QIcon.fromTheme(u"applications-development"))
        self.actionSettings.setIcon(icon3)
        self.actionSettings.setMenuRole(QAction.MenuRole.NoRole)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setEnabled(True)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.centralwidget.sizePolicy().hasHeightForWidth())
        self.centralwidget.setSizePolicy(sizePolicy)
        self.centralwidget.setMinimumSize(QSize(500, 450))
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.testReportTabWidget = QTabWidget(self.centralwidget)
        self.testReportTabWidget.setObjectName(u"testReportTabWidget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.testReportTabWidget.sizePolicy().hasHeightForWidth())
        self.testReportTabWidget.setSizePolicy(sizePolicy1)
        self.basicInfoTab = QWidget()
        self.basicInfoTab.setObjectName(u"basicInfoTab")
        self.verticalLayout_2 = QVBoxLayout(self.basicInfoTab)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.seForm = QFormLayout()
        self.seForm.setObjectName(u"seForm")
        self.seForm.setContentsMargins(-1, -1, -1, 0)
        self.seFormHeader = QLabel(self.basicInfoTab)
        self.seFormHeader.setObjectName(u"seFormHeader")
        font1 = QFont()
        font1.setPointSize(11)
        font1.setBold(True)
        self.seFormHeader.setFont(font1)

        self.seForm.setWidget(1, QFormLayout.ItemRole.LabelRole, self.seFormHeader)

        self.seFormLabel = QLabel(self.basicInfoTab)
        self.seFormLabel.setObjectName(u"seFormLabel")

        self.seForm.setWidget(2, QFormLayout.ItemRole.LabelRole, self.seFormLabel)

        self.seComboBox = QComboBox(self.basicInfoTab)
        self.seComboBox.setObjectName(u"seComboBox")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.seComboBox.sizePolicy().hasHeightForWidth())
        self.seComboBox.setSizePolicy(sizePolicy2)
        self.seComboBox.setMaximumSize(QSize(200, 16777215))

        self.seForm.setWidget(2, QFormLayout.ItemRole.FieldRole, self.seComboBox)


        self.verticalLayout_2.addLayout(self.seForm)

        self.seDetailsGrid = QGridLayout()
        self.seDetailsGrid.setObjectName(u"seDetailsGrid")
        self.seDetailsGrid.setHorizontalSpacing(6)
        self.seDetailsGrid.setVerticalSpacing(0)
        self.seDetailsGrid.setContentsMargins(-1, -1, -1, 0)
        self.seHpDisp = QLabel(self.basicInfoTab)
        self.seHpDisp.setObjectName(u"seHpDisp")

        self.seDetailsGrid.addWidget(self.seHpDisp, 2, 1, 1, 1)

        self.seFullNameDisp = QLabel(self.basicInfoTab)
        self.seFullNameDisp.setObjectName(u"seFullNameDisp")

        self.seDetailsGrid.addWidget(self.seFullNameDisp, 0, 1, 1, 1)

        self.sePosDisp = QLabel(self.basicInfoTab)
        self.sePosDisp.setObjectName(u"sePosDisp")

        self.seDetailsGrid.addWidget(self.sePosDisp, 1, 1, 1, 1)

        self.seEmailLabel = QLabel(self.basicInfoTab)
        self.seEmailLabel.setObjectName(u"seEmailLabel")
        self.seEmailLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.seDetailsGrid.addWidget(self.seEmailLabel, 3, 0, 1, 1)

        self.sePosLabel = QLabel(self.basicInfoTab)
        self.sePosLabel.setObjectName(u"sePosLabel")
        self.sePosLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.seDetailsGrid.addWidget(self.sePosLabel, 1, 0, 1, 1)

        self.seFullNameLabel = QLabel(self.basicInfoTab)
        self.seFullNameLabel.setObjectName(u"seFullNameLabel")
        self.seFullNameLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.seDetailsGrid.addWidget(self.seFullNameLabel, 0, 0, 1, 1)

        self.seEmailDisp = QLabel(self.basicInfoTab)
        self.seEmailDisp.setObjectName(u"seEmailDisp")

        self.seDetailsGrid.addWidget(self.seEmailDisp, 3, 1, 1, 1)

        self.seHpLabel = QLabel(self.basicInfoTab)
        self.seHpLabel.setObjectName(u"seHpLabel")
        self.seHpLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.seDetailsGrid.addWidget(self.seHpLabel, 2, 0, 1, 1)

        self.seDetailsGrid.setColumnStretch(1, 1)

        self.verticalLayout_2.addLayout(self.seDetailsGrid)

        self.basicInfoHLine = QFrame(self.basicInfoTab)
        self.basicInfoHLine.setObjectName(u"basicInfoHLine")
        self.basicInfoHLine.setFrameShape(QFrame.Shape.HLine)
        self.basicInfoHLine.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.basicInfoHLine)

        self.verticalLayout_7 = QVBoxLayout()
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(-1, -1, -1, 0)
        self.reportTitleLabel = QLabel(self.basicInfoTab)
        self.reportTitleLabel.setObjectName(u"reportTitleLabel")
        self.reportTitleLabel.setFont(font1)

        self.verticalLayout_7.addWidget(self.reportTitleLabel)

        self.appTitleLineEdit = QLineEdit(self.basicInfoTab)
        self.appTitleLineEdit.setObjectName(u"appTitleLineEdit")

        self.verticalLayout_7.addWidget(self.appTitleLineEdit)


        self.verticalLayout_2.addLayout(self.verticalLayout_7)

        self.line_2 = QFrame(self.basicInfoTab)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_2)

        self.header_2 = QLabel(self.basicInfoTab)
        self.header_2.setObjectName(u"header_2")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.header_2.sizePolicy().hasHeightForWidth())
        self.header_2.setSizePolicy(sizePolicy3)
        self.header_2.setFont(font1)
        self.header_2.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.verticalLayout_2.addWidget(self.header_2)

        self.companyForm = QFormLayout()
        self.companyForm.setObjectName(u"companyForm")
        self.companyForm.setLabelAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignTop)
        self.companyForm.setContentsMargins(-1, 0, -1, -1)
        self.fullNameLabel = QLabel(self.basicInfoTab)
        self.fullNameLabel.setObjectName(u"fullNameLabel")

        self.companyForm.setWidget(2, QFormLayout.ItemRole.LabelRole, self.fullNameLabel)

        self.compFullNameLine = QLineEdit(self.basicInfoTab)
        self.compFullNameLine.setObjectName(u"compFullNameLine")

        self.companyForm.setWidget(2, QFormLayout.ItemRole.FieldRole, self.compFullNameLine)

        self.shortNameLabel = QLabel(self.basicInfoTab)
        self.shortNameLabel.setObjectName(u"shortNameLabel")

        self.companyForm.setWidget(3, QFormLayout.ItemRole.LabelRole, self.shortNameLabel)

        self.compShortNameLine = QLineEdit(self.basicInfoTab)
        self.compShortNameLine.setObjectName(u"compShortNameLine")

        self.companyForm.setWidget(3, QFormLayout.ItemRole.FieldRole, self.compShortNameLine)

        self.industryLabel = QLabel(self.basicInfoTab)
        self.industryLabel.setObjectName(u"industryLabel")

        self.companyForm.setWidget(4, QFormLayout.ItemRole.LabelRole, self.industryLabel)

        self.compIndustryCombo = QComboBox(self.basicInfoTab)
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.addItem("")
        self.compIndustryCombo.setObjectName(u"compIndustryCombo")
        self.compIndustryCombo.setMaximumSize(QSize(200, 16777215))

        self.companyForm.setWidget(4, QFormLayout.ItemRole.FieldRole, self.compIndustryCombo)


        self.verticalLayout_2.addLayout(self.companyForm)

        self.verticalSpacer_5 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_2.addItem(self.verticalSpacer_5)

        self.basicInfoButtons = QHBoxLayout()
        self.basicInfoButtons.setObjectName(u"basicInfoButtons")
        self.basicInfoButtons.setContentsMargins(-1, -1, -1, 0)
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.basicInfoButtons.addItem(self.horizontalSpacer)

        self.basicInfoNextPush = QPushButton(self.basicInfoTab)
        self.basicInfoNextPush.setObjectName(u"basicInfoNextPush")
        sizePolicy.setHeightForWidth(self.basicInfoNextPush.sizePolicy().hasHeightForWidth())
        self.basicInfoNextPush.setSizePolicy(sizePolicy)

        self.basicInfoButtons.addWidget(self.basicInfoNextPush)


        self.verticalLayout_2.addLayout(self.basicInfoButtons)

        self.testReportTabWidget.addTab(self.basicInfoTab, "")
        self.applicationTab = QWidget()
        self.applicationTab.setObjectName(u"applicationTab")
        self.verticalLayout_3 = QVBoxLayout(self.applicationTab)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.applicationTabHeader = QLabel(self.applicationTab)
        self.applicationTabHeader.setObjectName(u"applicationTabHeader")
        self.applicationTabHeader.setFont(font1)

        self.verticalLayout_3.addWidget(self.applicationTabHeader)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setLabelAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.appLabel = QLabel(self.applicationTab)
        self.appLabel.setObjectName(u"appLabel")
        self.appLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.appLabel)

        self.appTextEdit = QPlainTextEdit(self.applicationTab)
        self.appTextEdit.setObjectName(u"appTextEdit")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Maximum)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.appTextEdit.sizePolicy().hasHeightForWidth())
        self.appTextEdit.setSizePolicy(sizePolicy4)
        self.appTextEdit.setMinimumSize(QSize(500, 0))
        self.appTextEdit.setMaximumSize(QSize(700, 90))
        self.appTextEdit.setTabChangesFocus(True)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.appTextEdit)

        self.addReqLabel = QLabel(self.applicationTab)
        self.addReqLabel.setObjectName(u"addReqLabel")
        self.addReqLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.addReqLabel.setWordWrap(True)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.addReqLabel)

        self.addReqTextEdit = QPlainTextEdit(self.applicationTab)
        self.addReqTextEdit.setObjectName(u"addReqTextEdit")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Maximum)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.addReqTextEdit.sizePolicy().hasHeightForWidth())
        self.addReqTextEdit.setSizePolicy(sizePolicy5)
        self.addReqTextEdit.setMaximumSize(QSize(700, 90))
        self.addReqTextEdit.setTabChangesFocus(True)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.addReqTextEdit)

        self.productLabel = QLabel(self.applicationTab)
        self.productLabel.setObjectName(u"productLabel")
        self.productLabel.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.productLabel)

        self.appProductLineEdit = QLineEdit(self.applicationTab)
        self.appProductLineEdit.setObjectName(u"appProductLineEdit")
        self.appProductLineEdit.setMaximumSize(QSize(200, 16777215))

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.appProductLineEdit)


        self.verticalLayout_3.addLayout(self.formLayout)

        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.toolsCombo = QComboBox(self.applicationTab)
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.addItem("")
        self.toolsCombo.setObjectName(u"toolsCombo")
        sizePolicy2.setHeightForWidth(self.toolsCombo.sizePolicy().hasHeightForWidth())
        self.toolsCombo.setSizePolicy(sizePolicy2)
        self.toolsCombo.setMaximumSize(QSize(700, 16777215))

        self.gridLayout_3.addWidget(self.toolsCombo, 0, 1, 1, 1)

        self.toolsDelete = QPushButton(self.applicationTab)
        self.toolsDelete.setObjectName(u"toolsDelete")
        sizePolicy2.setHeightForWidth(self.toolsDelete.sizePolicy().hasHeightForWidth())
        self.toolsDelete.setSizePolicy(sizePolicy2)
        self.toolsDelete.setMaximumSize(QSize(700, 16777215))

        self.gridLayout_3.addWidget(self.toolsDelete, 1, 2, 1, 1)

        self.toolsAdd = QPushButton(self.applicationTab)
        self.toolsAdd.setObjectName(u"toolsAdd")
        sizePolicy2.setHeightForWidth(self.toolsAdd.sizePolicy().hasHeightForWidth())
        self.toolsAdd.setSizePolicy(sizePolicy2)

        self.gridLayout_3.addWidget(self.toolsAdd, 0, 2, 1, 1)

        self.toolsList = QListWidget(self.applicationTab)
        self.toolsList.setObjectName(u"toolsList")
        sizePolicy5.setHeightForWidth(self.toolsList.sizePolicy().hasHeightForWidth())
        self.toolsList.setSizePolicy(sizePolicy5)
        self.toolsList.setMinimumSize(QSize(0, 65))
        self.toolsList.setMaximumSize(QSize(700, 100))
        font2 = QFont()
        font2.setPointSize(9)
        self.toolsList.setFont(font2)
        self.toolsList.setAutoScroll(True)
        self.toolsList.setAutoScrollMargin(16)
        self.toolsList.setSpacing(0)
        self.toolsList.setUniformItemSizes(True)

        self.gridLayout_3.addWidget(self.toolsList, 1, 1, 1, 1)

        self.label_3 = QLabel(self.applicationTab)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout_3.addWidget(self.label_3, 0, 0, 1, 1)

        self.label_6 = QLabel(self.applicationTab)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTop|Qt.AlignmentFlag.AlignTrailing)
        self.label_6.setWordWrap(True)

        self.gridLayout_3.addWidget(self.label_6, 1, 0, 1, 1)

        self.gridLayout_3.setColumnStretch(1, 1)

        self.verticalLayout_3.addLayout(self.gridLayout_3)

        self.verticalSpacer_6 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_3.addItem(self.verticalSpacer_6)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(-1, -1, -1, 0)
        self.applicationBackPush = QPushButton(self.applicationTab)
        self.applicationBackPush.setObjectName(u"applicationBackPush")

        self.horizontalLayout_7.addWidget(self.applicationBackPush)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer_5)

        self.applicationNextPush = QPushButton(self.applicationTab)
        self.applicationNextPush.setObjectName(u"applicationNextPush")

        self.horizontalLayout_7.addWidget(self.applicationNextPush)


        self.verticalLayout_3.addLayout(self.horizontalLayout_7)

        self.testReportTabWidget.addTab(self.applicationTab, "")
        self.modelSelectionTab = QWidget()
        self.modelSelectionTab.setObjectName(u"modelSelectionTab")
        self.verticalLayout_4 = QVBoxLayout(self.modelSelectionTab)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(9, 9, 9, 9)
        self.partsSelectionHeaderWidget = QWidget(self.modelSelectionTab)
        self.partsSelectionHeaderWidget.setObjectName(u"partsSelectionHeaderWidget")
        self.partsSelectionHeaderWidget.setEnabled(True)
        self.verticalLayout_12 = QVBoxLayout(self.partsSelectionHeaderWidget)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(5, 0, 5, 0)
        self.label_10 = QLabel(self.partsSelectionHeaderWidget)
        self.label_10.setObjectName(u"label_10")
        font3 = QFont()
        font3.setPointSize(11)
        font3.setBold(True)
        font3.setItalic(False)
        font3.setUnderline(True)
        self.label_10.setFont(font3)

        self.verticalLayout_12.addWidget(self.label_10)


        self.verticalLayout_4.addWidget(self.partsSelectionHeaderWidget)

        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.modelTypeLabel = QLabel(self.modelSelectionTab)
        self.modelTypeLabel.setObjectName(u"modelTypeLabel")
        self.modelTypeLabel.setFont(font1)
        self.modelTypeLabel.setMargin(2)

        self.gridLayout_2.addWidget(self.modelTypeLabel, 2, 0, 1, 1)

        self.horizontalSpacer_3 = QSpacerItem(30, 20, QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        self.gridLayout_2.addItem(self.horizontalSpacer_3, 2, 1, 1, 1)

        self.attachmentCheckBox = QCheckBox(self.modelSelectionTab)
        self.attachmentCheckBox.setObjectName(u"attachmentCheckBox")
        self.attachmentCheckBox.setFont(font1)

        self.gridLayout_2.addWidget(self.attachmentCheckBox, 2, 2, 1, 1)

        self.attachmentComboBox = QComboBox(self.modelSelectionTab)
        self.attachmentComboBox.setObjectName(u"attachmentComboBox")

        self.gridLayout_2.addWidget(self.attachmentComboBox, 2, 3, 1, 1)

        self.modelTypeComboBox = QComboBox(self.modelSelectionTab)
        self.modelTypeComboBox.addItem("")
        self.modelTypeComboBox.addItem("")
        self.modelTypeComboBox.setObjectName(u"modelTypeComboBox")

        self.gridLayout_2.addWidget(self.modelTypeComboBox, 3, 0, 1, 1)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.ivGenLabel = QLabel(self.modelSelectionTab)
        self.ivGenLabel.setObjectName(u"ivGenLabel")
        self.ivGenLabel.setFont(font1)

        self.horizontalLayout_13.addWidget(self.ivGenLabel)

        self.ivGenComboBox = QComboBox(self.modelSelectionTab)
        self.ivGenComboBox.addItem("")
        self.ivGenComboBox.addItem("")
        self.ivGenComboBox.addItem("")
        self.ivGenComboBox.setObjectName(u"ivGenComboBox")

        self.horizontalLayout_13.addWidget(self.ivGenComboBox)

        self.horizontalLayout_13.setStretch(1, 1)

        self.gridLayout_2.addLayout(self.horizontalLayout_13, 1, 0, 1, 1)

        self.modelComboBox = QComboBox(self.modelSelectionTab)
        self.modelComboBox.setObjectName(u"modelComboBox")
        sizePolicy6 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy6.setHorizontalStretch(0)
        sizePolicy6.setVerticalStretch(0)
        sizePolicy6.setHeightForWidth(self.modelComboBox.sizePolicy().hasHeightForWidth())
        self.modelComboBox.setSizePolicy(sizePolicy6)
        self.modelComboBox.setMinimumSize(QSize(200, 0))

        self.gridLayout_2.addWidget(self.modelComboBox, 1, 3, 1, 1)

        self.modelNameLabel = QLabel(self.modelSelectionTab)
        self.modelNameLabel.setObjectName(u"modelNameLabel")
        self.modelNameLabel.setFont(font1)
        self.modelNameLabel.setMargin(2)

        self.gridLayout_2.addWidget(self.modelNameLabel, 1, 2, 1, 1)

        self.line_6 = QFrame(self.modelSelectionTab)
        self.line_6.setObjectName(u"line_6")
        self.line_6.setFrameShape(QFrame.Shape.HLine)
        self.line_6.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout_2.addWidget(self.line_6, 0, 3, 1, 1)

        self.polarizerCheckBox = QCheckBox(self.modelSelectionTab)
        self.polarizerCheckBox.setObjectName(u"polarizerCheckBox")
        self.polarizerCheckBox.setFont(font1)

        self.gridLayout_2.addWidget(self.polarizerCheckBox, 3, 2, 1, 1)

        self.polarizerComboBox = QComboBox(self.modelSelectionTab)
        self.polarizerComboBox.addItem("")
        self.polarizerComboBox.addItem("")
        self.polarizerComboBox.setObjectName(u"polarizerComboBox")

        self.gridLayout_2.addWidget(self.polarizerComboBox, 3, 3, 1, 1)

        self.gridLayout_2.setColumnStretch(3, 1)

        self.verticalLayout_4.addLayout(self.gridLayout_2)

        self.line_3 = QFrame(self.modelSelectionTab)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_4.addWidget(self.line_3)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, -1, -1, 0)
        self.fullPartsListLabel = QLabel(self.modelSelectionTab)
        self.fullPartsListLabel.setObjectName(u"fullPartsListLabel")
        font4 = QFont()
        font4.setPointSize(11)
        font4.setBold(True)
        font4.setUnderline(True)
        self.fullPartsListLabel.setFont(font4)
        self.fullPartsListLabel.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft)

        self.horizontalLayout_2.addWidget(self.fullPartsListLabel)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_4)

        self.customizePartsListPush = QPushButton(self.modelSelectionTab)
        self.customizePartsListPush.setObjectName(u"customizePartsListPush")
        sizePolicy6.setHeightForWidth(self.customizePartsListPush.sizePolicy().hasHeightForWidth())
        self.customizePartsListPush.setSizePolicy(sizePolicy6)
        font5 = QFont()
        font5.setPointSize(10)
        self.customizePartsListPush.setFont(font5)

        self.horizontalLayout_2.addWidget(self.customizePartsListPush)

        self.horizontalLayout_2.setStretch(2, 1)

        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.partsListPreviewTable = QTableWidget(self.modelSelectionTab)
        if (self.partsListPreviewTable.columnCount() < 3):
            self.partsListPreviewTable.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.partsListPreviewTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.partsListPreviewTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.partsListPreviewTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.partsListPreviewTable.setObjectName(u"partsListPreviewTable")
        self.partsListPreviewTable.setEnabled(True)
        sizePolicy7 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.MinimumExpanding)
        sizePolicy7.setHorizontalStretch(0)
        sizePolicy7.setVerticalStretch(0)
        sizePolicy7.setHeightForWidth(self.partsListPreviewTable.sizePolicy().hasHeightForWidth())
        self.partsListPreviewTable.setSizePolicy(sizePolicy7)
        self.partsListPreviewTable.setMinimumSize(QSize(0, 295))
        self.partsListPreviewTable.setFont(font5)
        self.partsListPreviewTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.partsListPreviewTable.horizontalHeader().setStretchLastSection(False)

        self.verticalLayout_4.addWidget(self.partsListPreviewTable)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.MinimumExpanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(-1, -1, -1, 0)
        self.ivModelBackPush = QPushButton(self.modelSelectionTab)
        self.ivModelBackPush.setObjectName(u"ivModelBackPush")

        self.horizontalLayout_5.addWidget(self.ivModelBackPush)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_2)

        self.ivModelNextPush = QPushButton(self.modelSelectionTab)
        self.ivModelNextPush.setObjectName(u"ivModelNextPush")

        self.horizontalLayout_5.addWidget(self.ivModelNextPush)


        self.verticalLayout_4.addLayout(self.horizontalLayout_5)

        self.testReportTabWidget.addTab(self.modelSelectionTab, "")
        self.mountingTab = QWidget()
        self.mountingTab.setObjectName(u"mountingTab")
        self.verticalLayout_5 = QVBoxLayout(self.mountingTab)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.toSurfaceSpinBox = QSpinBox(self.mountingTab)
        self.toSurfaceSpinBox.setObjectName(u"toSurfaceSpinBox")
        self.toSurfaceSpinBox.setMaximum(9999)

        self.horizontalLayout_15.addWidget(self.toSurfaceSpinBox)

        self.label_8 = QLabel(self.mountingTab)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_15.addWidget(self.label_8)

        self.zoomComboBox = QComboBox(self.mountingTab)
        self.zoomComboBox.addItem("")
        self.zoomComboBox.addItem("")
        self.zoomComboBox.addItem("")
        self.zoomComboBox.setObjectName(u"zoomComboBox")

        self.horizontalLayout_15.addWidget(self.zoomComboBox)

        self.horizontalLayout_15.setStretch(0, 1)

        self.gridLayout.addLayout(self.horizontalLayout_15, 1, 2, 1, 1)

        self.ivHorizontalRadio = QRadioButton(self.mountingTab)
        self.ivOrientationRadioGroup = QButtonGroup(MainWindow)
        self.ivOrientationRadioGroup.setObjectName(u"ivOrientationRadioGroup")
        self.ivOrientationRadioGroup.addButton(self.ivHorizontalRadio)
        self.ivHorizontalRadio.setObjectName(u"ivHorizontalRadio")

        self.gridLayout.addWidget(self.ivHorizontalRadio, 2, 0, 1, 1)

        self.bgColorLineEdit = QLineEdit(self.mountingTab)
        self.bgColorLineEdit.setObjectName(u"bgColorLineEdit")
        sizePolicy2.setHeightForWidth(self.bgColorLineEdit.sizePolicy().hasHeightForWidth())
        self.bgColorLineEdit.setSizePolicy(sizePolicy2)
        self.bgColorLineEdit.setMaximumSize(QSize(300, 16777215))

        self.gridLayout.addWidget(self.bgColorLineEdit, 2, 2, 1, 1)

        self.ivOrientationLabel = QLabel(self.mountingTab)
        self.ivOrientationLabel.setObjectName(u"ivOrientationLabel")
        sizePolicy2.setHeightForWidth(self.ivOrientationLabel.sizePolicy().hasHeightForWidth())
        self.ivOrientationLabel.setSizePolicy(sizePolicy2)
        self.ivOrientationLabel.setFont(font1)
        self.ivOrientationLabel.setMargin(2)

        self.gridLayout.addWidget(self.ivOrientationLabel, 0, 0, 1, 1)

        self.label_4 = QLabel(self.mountingTab)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_4, 2, 1, 1, 1)

        self.label_7 = QLabel(self.mountingTab)
        self.label_7.setObjectName(u"label_7")
        sizePolicy3.setHeightForWidth(self.label_7.sizePolicy().hasHeightForWidth())
        self.label_7.setSizePolicy(sizePolicy3)
        self.label_7.setMaximumSize(QSize(16777, 16777215))
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.label_7.setWordWrap(False)

        self.gridLayout.addWidget(self.label_7, 1, 1, 1, 1)

        self.ivVerticalRadio = QRadioButton(self.mountingTab)
        self.ivOrientationRadioGroup.addButton(self.ivVerticalRadio)
        self.ivVerticalRadio.setObjectName(u"ivVerticalRadio")
        sizePolicy8 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy8.setHorizontalStretch(0)
        sizePolicy8.setVerticalStretch(0)
        sizePolicy8.setHeightForWidth(self.ivVerticalRadio.sizePolicy().hasHeightForWidth())
        self.ivVerticalRadio.setSizePolicy(sizePolicy8)
        self.ivVerticalRadio.setChecked(True)

        self.gridLayout.addWidget(self.ivVerticalRadio, 1, 0, 1, 1)

        self.label_5 = QLabel(self.mountingTab)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font1)
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)

        self.gridLayout.addWidget(self.label_5, 0, 1, 1, 1)


        self.verticalLayout_5.addLayout(self.gridLayout)

        self.mountingImageLabel = QLabel(self.mountingTab)
        self.mountingImageLabel.setObjectName(u"mountingImageLabel")
        self.mountingImageLabel.setFont(font1)

        self.verticalLayout_5.addWidget(self.mountingImageLabel)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, 0, -1, -1)
        self.mountingImageAdd = QPushButton(self.mountingTab)
        self.mountingImageAdd.setObjectName(u"mountingImageAdd")
        sizePolicy6.setHeightForWidth(self.mountingImageAdd.sizePolicy().hasHeightForWidth())
        self.mountingImageAdd.setSizePolicy(sizePolicy6)
        self.mountingImageAdd.setFont(font)

        self.horizontalLayout_3.addWidget(self.mountingImageAdd)

        self.mountingImageRemove = QPushButton(self.mountingTab)
        self.mountingImageRemove.setObjectName(u"mountingImageRemove")
        sizePolicy6.setHeightForWidth(self.mountingImageRemove.sizePolicy().hasHeightForWidth())
        self.mountingImageRemove.setSizePolicy(sizePolicy6)
        self.mountingImageRemove.setMaximumSize(QSize(23006, 16777215))

        self.horizontalLayout_3.addWidget(self.mountingImageRemove)

        self.line = QFrame(self.mountingTab)
        self.line.setObjectName(u"line")
        self.line.setFrameShape(QFrame.Shape.VLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.horizontalLayout_3.addWidget(self.line)

        self.mountingImagePathLabel = QLabel(self.mountingTab)
        self.mountingImagePathLabel.setObjectName(u"mountingImagePathLabel")

        self.horizontalLayout_3.addWidget(self.mountingImagePathLabel)

        self.horizontalLayout_3.setStretch(3, 1)

        self.verticalLayout_5.addLayout(self.horizontalLayout_3)

        self.mountingImagePreview = DropLabel(self.mountingTab)
        self.mountingImagePreview.setObjectName(u"mountingImagePreview")
        font6 = QFont()
        font6.setPointSize(11)
        font6.setItalic(True)
        self.mountingImagePreview.setFont(font6)
        self.mountingImagePreview.setStyleSheet(u"border: 2px dashed #636363;\n"
"border-radius: 8px;")
        self.mountingImagePreview.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.mountingImagePreview)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(-1, -1, -1, 0)
        self.mountingBackPush = QPushButton(self.mountingTab)
        self.mountingBackPush.setObjectName(u"mountingBackPush")

        self.horizontalLayout_6.addWidget(self.mountingBackPush)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_8)

        self.mountingNextPush = QPushButton(self.mountingTab)
        self.mountingNextPush.setObjectName(u"mountingNextPush")

        self.horizontalLayout_6.addWidget(self.mountingNextPush)


        self.verticalLayout_5.addLayout(self.horizontalLayout_6)

        self.verticalLayout_5.setStretch(3, 1)
        self.testReportTabWidget.addTab(self.mountingTab, "")
        self.resultsTab = QWidget()
        self.resultsTab.setObjectName(u"resultsTab")
        self.verticalLayout_8 = QVBoxLayout(self.resultsTab)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.frame = QFrame(self.resultsTab)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.frame)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.resultsImageContainer = QStackedWidget(self.frame)
        self.resultsImageContainer.setObjectName(u"resultsImageContainer")

        self.verticalLayout_9.addWidget(self.resultsImageContainer)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, 0, -1, -1)
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_6)

        self.imagePanelPreviousPush = QPushButton(self.frame)
        self.imagePanelPreviousPush.setObjectName(u"imagePanelPreviousPush")
        sizePolicy.setHeightForWidth(self.imagePanelPreviousPush.sizePolicy().hasHeightForWidth())
        self.imagePanelPreviousPush.setSizePolicy(sizePolicy)
        self.imagePanelPreviousPush.setMinimumSize(QSize(0, 0))
        self.imagePanelPreviousPush.setMaximumSize(QSize(30, 16777215))
        font7 = QFont()
        font7.setPointSize(8)
        self.imagePanelPreviousPush.setFont(font7)
        self.imagePanelPreviousPush.setIconSize(QSize(16, 16))

        self.horizontalLayout.addWidget(self.imagePanelPreviousPush)

        self.imageEntryTrackerLabel = QLabel(self.frame)
        self.imageEntryTrackerLabel.setObjectName(u"imageEntryTrackerLabel")
        self.imageEntryTrackerLabel.setFont(font2)
        self.imageEntryTrackerLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.imageEntryTrackerLabel)

        self.imagePanelNextPush = QPushButton(self.frame)
        self.imagePanelNextPush.setObjectName(u"imagePanelNextPush")
        sizePolicy.setHeightForWidth(self.imagePanelNextPush.sizePolicy().hasHeightForWidth())
        self.imagePanelNextPush.setSizePolicy(sizePolicy)
        self.imagePanelNextPush.setMaximumSize(QSize(30, 16777215))
        self.imagePanelNextPush.setFont(font7)

        self.horizontalLayout.addWidget(self.imagePanelNextPush)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_7)


        self.verticalLayout_9.addLayout(self.horizontalLayout)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.imagePanelRemovePush = QPushButton(self.frame)
        self.imagePanelRemovePush.setObjectName(u"imagePanelRemovePush")

        self.horizontalLayout_10.addWidget(self.imagePanelRemovePush)

        self.horizontalSpacer_11 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_11)

        self.imagePanelMoveUp = QPushButton(self.frame)
        self.imagePanelMoveUp.setObjectName(u"imagePanelMoveUp")

        self.horizontalLayout_10.addWidget(self.imagePanelMoveUp)

        self.imagePanelMoveDown = QPushButton(self.frame)
        self.imagePanelMoveDown.setObjectName(u"imagePanelMoveDown")

        self.horizontalLayout_10.addWidget(self.imagePanelMoveDown)

        self.horizontalSpacer_12 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_10.addItem(self.horizontalSpacer_12)

        self.imagePanelAddPush = QPushButton(self.frame)
        self.imagePanelAddPush.setObjectName(u"imagePanelAddPush")

        self.horizontalLayout_10.addWidget(self.imagePanelAddPush)


        self.verticalLayout_9.addLayout(self.horizontalLayout_10)


        self.verticalLayout_8.addWidget(self.frame)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(-1, -1, -1, 0)
        self.resultsBackPush = QPushButton(self.resultsTab)
        self.resultsBackPush.setObjectName(u"resultsBackPush")

        self.horizontalLayout_9.addWidget(self.resultsBackPush)

        self.horizontalSpacer_10 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_10)

        self.resultsNextPush = QPushButton(self.resultsTab)
        self.resultsNextPush.setObjectName(u"resultsNextPush")

        self.horizontalLayout_9.addWidget(self.resultsNextPush)


        self.verticalLayout_8.addLayout(self.horizontalLayout_9)

        self.testReportTabWidget.addTab(self.resultsTab, "")
        self.limitationTab = QWidget()
        self.limitationTab.setObjectName(u"limitationTab")
        self.verticalLayout_6 = QVBoxLayout(self.limitationTab)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label = QLabel(self.limitationTab)
        self.label.setObjectName(u"label")
        self.label.setFont(font1)

        self.verticalLayout_6.addWidget(self.label)

        self.verdictLineEdit = QLineEdit(self.limitationTab)
        self.verdictLineEdit.setObjectName(u"verdictLineEdit")

        self.verticalLayout_6.addWidget(self.verdictLineEdit)

        self.verticalSpacer_7 = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)

        self.verticalLayout_6.addItem(self.verticalSpacer_7)

        self.label_2 = QLabel(self.limitationTab)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setFont(font1)

        self.verticalLayout_6.addWidget(self.label_2)

        self.formLayout_2 = QFormLayout()
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.limitation1Label = QLabel(self.limitationTab)
        self.limitation1Label.setObjectName(u"limitation1Label")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.limitation1Label)

        self.limitation1LineEdit = QLineEdit(self.limitationTab)
        self.limitation1LineEdit.setObjectName(u"limitation1LineEdit")

        self.formLayout_2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.limitation1LineEdit)

        self.limitation2Label = QLabel(self.limitationTab)
        self.limitation2Label.setObjectName(u"limitation2Label")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.LabelRole, self.limitation2Label)

        self.limitation3Label = QLabel(self.limitationTab)
        self.limitation3Label.setObjectName(u"limitation3Label")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.LabelRole, self.limitation3Label)

        self.limitation2LineEdit = QLineEdit(self.limitationTab)
        self.limitation2LineEdit.setObjectName(u"limitation2LineEdit")

        self.formLayout_2.setWidget(1, QFormLayout.ItemRole.FieldRole, self.limitation2LineEdit)

        self.limitation3LineEdit = QLineEdit(self.limitationTab)
        self.limitation3LineEdit.setObjectName(u"limitation3LineEdit")

        self.formLayout_2.setWidget(2, QFormLayout.ItemRole.FieldRole, self.limitation3LineEdit)

        self.limitation4Label = QLabel(self.limitationTab)
        self.limitation4Label.setObjectName(u"limitation4Label")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.LabelRole, self.limitation4Label)

        self.limitation4LineEdit = QLineEdit(self.limitationTab)
        self.limitation4LineEdit.setObjectName(u"limitation4LineEdit")

        self.formLayout_2.setWidget(3, QFormLayout.ItemRole.FieldRole, self.limitation4LineEdit)

        self.limitation5Label = QLabel(self.limitationTab)
        self.limitation5Label.setObjectName(u"limitation5Label")

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.LabelRole, self.limitation5Label)

        self.limitation5LineEdit = QLineEdit(self.limitationTab)
        self.limitation5LineEdit.setObjectName(u"limitation5LineEdit")

        self.formLayout_2.setWidget(4, QFormLayout.ItemRole.FieldRole, self.limitation5LineEdit)


        self.verticalLayout_6.addLayout(self.formLayout_2)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_6.addItem(self.verticalSpacer_4)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(-1, -1, -1, 0)
        self.summaryBackPush = QPushButton(self.limitationTab)
        self.summaryBackPush.setObjectName(u"summaryBackPush")

        self.horizontalLayout_8.addWidget(self.summaryBackPush)

        self.horizontalSpacer_9 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_9)

        self.previewPush = QPushButton(self.limitationTab)
        self.previewPush.setObjectName(u"previewPush")

        self.horizontalLayout_8.addWidget(self.previewPush)

        self.submitPush = QPushButton(self.limitationTab)
        self.submitPush.setObjectName(u"submitPush")

        self.horizontalLayout_8.addWidget(self.submitPush)


        self.verticalLayout_6.addLayout(self.horizontalLayout_8)

        self.testReportTabWidget.addTab(self.limitationTab, "")

        self.verticalLayout.addWidget(self.testReportTabWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.toolBar = QToolBar(MainWindow)
        self.toolBar.setObjectName(u"toolBar")
        self.toolBar.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.toolBar.setOrientation(Qt.Orientation.Horizontal)
        self.toolBar.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
        MainWindow.addToolBar(Qt.ToolBarArea.TopToolBarArea, self.toolBar)
        self.statusBar = QStatusBar(MainWindow)
        self.statusBar.setObjectName(u"statusBar")
        MainWindow.setStatusBar(self.statusBar)
        QWidget.setTabOrder(self.seComboBox, self.compFullNameLine)
        QWidget.setTabOrder(self.compFullNameLine, self.compShortNameLine)
        QWidget.setTabOrder(self.compShortNameLine, self.compIndustryCombo)
        QWidget.setTabOrder(self.compIndustryCombo, self.basicInfoNextPush)
        QWidget.setTabOrder(self.basicInfoNextPush, self.appTextEdit)
        QWidget.setTabOrder(self.appTextEdit, self.addReqTextEdit)
        QWidget.setTabOrder(self.addReqTextEdit, self.appProductLineEdit)
        QWidget.setTabOrder(self.appProductLineEdit, self.toolsCombo)
        QWidget.setTabOrder(self.toolsCombo, self.toolsAdd)
        QWidget.setTabOrder(self.toolsAdd, self.toolsList)
        QWidget.setTabOrder(self.toolsList, self.toolsDelete)
        QWidget.setTabOrder(self.toolsDelete, self.applicationNextPush)
        QWidget.setTabOrder(self.applicationNextPush, self.ivModelNextPush)

        self.toolBar.addAction(self.actionReset)
        self.toolBar.addAction(self.actionSettings)
        self.toolBar.addAction(self.actionLoad)
        self.toolBar.addAction(self.actionCommit)

        self.retranslateUi(MainWindow)

        self.testReportTabWidget.setCurrentIndex(4)
        self.seComboBox.setCurrentIndex(-1)
        self.compIndustryCombo.setCurrentIndex(-1)
        self.toolsCombo.setCurrentIndex(-1)
        self.zoomComboBox.setCurrentIndex(-1)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"KEYENCE IV Test Report Generator", None))
        self.actionCommit.setText(QCoreApplication.translate("MainWindow", u"Commit to Database", None))
#if QT_CONFIG(tooltip)
        self.actionCommit.setToolTip(QCoreApplication.translate("MainWindow", u" Commit to Database", None))
#endif // QT_CONFIG(tooltip)
        self.actionReset.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
#if QT_CONFIG(tooltip)
        self.actionReset.setToolTip(QCoreApplication.translate("MainWindow", u"Restarts program & clears all fields.", None))
#endif // QT_CONFIG(tooltip)
        self.actionLoad.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.actionSettings.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.seFormHeader.setText(QCoreApplication.translate("MainWindow", u"SE Information", None))
        self.seFormLabel.setText(QCoreApplication.translate("MainWindow", u"Choose SE*", None))
        self.seComboBox.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select SE...", None))
        self.seHpDisp.setText("")
        self.seFullNameDisp.setText("")
        self.sePosDisp.setText("")
        self.seEmailLabel.setText(QCoreApplication.translate("MainWindow", u"Email:", None))
        self.sePosLabel.setText(QCoreApplication.translate("MainWindow", u"Position:", None))
        self.seFullNameLabel.setText(QCoreApplication.translate("MainWindow", u"Full Name:", None))
        self.seEmailDisp.setText("")
        self.seHpLabel.setText(QCoreApplication.translate("MainWindow", u"H/P:", None))
        self.reportTitleLabel.setText(QCoreApplication.translate("MainWindow", u"Report Title*", None))
        self.appTitleLineEdit.setText("")
        self.appTitleLineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Product Feature A/P", None))
        self.header_2.setText(QCoreApplication.translate("MainWindow", u"Enter Company Details", None))
        self.fullNameLabel.setText(QCoreApplication.translate("MainWindow", u"Full Name*", None))
        self.compFullNameLine.setText("")
        self.compFullNameLine.setPlaceholderText(QCoreApplication.translate("MainWindow", u"KEYENCE (M) SDN BHD", None))
        self.shortNameLabel.setText(QCoreApplication.translate("MainWindow", u"Short Name*", None))
        self.compShortNameLine.setPlaceholderText(QCoreApplication.translate("MainWindow", u"KEYENCE", None))
        self.industryLabel.setText(QCoreApplication.translate("MainWindow", u"Industry*", None))
        self.compIndustryCombo.setItemText(0, QCoreApplication.translate("MainWindow", u"Automotive", None))
        self.compIndustryCombo.setItemText(1, QCoreApplication.translate("MainWindow", u"Electrical Appliance", None))
        self.compIndustryCombo.setItemText(2, QCoreApplication.translate("MainWindow", u"Food & Packing", None))
        self.compIndustryCombo.setItemText(3, QCoreApplication.translate("MainWindow", u"Medical", None))
        self.compIndustryCombo.setItemText(4, QCoreApplication.translate("MainWindow", u"Plastic", None))
        self.compIndustryCombo.setItemText(5, QCoreApplication.translate("MainWindow", u"Rubber", None))
        self.compIndustryCombo.setItemText(6, QCoreApplication.translate("MainWindow", u"Semicon", None))
        self.compIndustryCombo.setItemText(7, QCoreApplication.translate("MainWindow", u"Electronics", None))
        self.compIndustryCombo.setItemText(8, QCoreApplication.translate("MainWindow", u"Other", None))

        self.compIndustryCombo.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Choose industry...", None))
        self.basicInfoNextPush.setText(QCoreApplication.translate("MainWindow", u"Next", None))
        self.testReportTabWidget.setTabText(self.testReportTabWidget.indexOf(self.basicInfoTab), QCoreApplication.translate("MainWindow", u"Basic Info", None))
        self.applicationTabHeader.setText(QCoreApplication.translate("MainWindow", u"Enter Application & Product Details", None))
        self.appLabel.setText(QCoreApplication.translate("MainWindow", u"Application*", None))
        self.appTextEdit.setPlainText("")
        self.appTextEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Explain the application in full. ", None))
        self.addReqLabel.setText(QCoreApplication.translate("MainWindow", u"Additional Requirement", None))
        self.addReqTextEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Add addtional requirements / constraints", None))
        self.productLabel.setText(QCoreApplication.translate("MainWindow", u"Product", None))
        self.appProductLineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Customer Product", None))
        self.toolsCombo.setItemText(0, QCoreApplication.translate("MainWindow", u"AI Differentiate", None))
        self.toolsCombo.setItemText(1, QCoreApplication.translate("MainWindow", u"AI Identify", None))
        self.toolsCombo.setItemText(2, QCoreApplication.translate("MainWindow", u"AI Count", None))
        self.toolsCombo.setItemText(3, QCoreApplication.translate("MainWindow", u"AI OCR", None))
        self.toolsCombo.setItemText(4, QCoreApplication.translate("MainWindow", u"AI Through Count", None))
        self.toolsCombo.setItemText(5, QCoreApplication.translate("MainWindow", u"Outline", None))
        self.toolsCombo.setItemText(6, QCoreApplication.translate("MainWindow", u"Color Area", None))
        self.toolsCombo.setItemText(7, QCoreApplication.translate("MainWindow", u"Edge", None))
        self.toolsCombo.setItemText(8, QCoreApplication.translate("MainWindow", u"Edge Pixels", None))
        self.toolsCombo.setItemText(9, QCoreApplication.translate("MainWindow", u"Width", None))
        self.toolsCombo.setItemText(10, QCoreApplication.translate("MainWindow", u"Diameter", None))
        self.toolsCombo.setItemText(11, QCoreApplication.translate("MainWindow", u"Pitch", None))
        self.toolsCombo.setItemText(12, QCoreApplication.translate("MainWindow", u"Blob Count", None))
        self.toolsCombo.setItemText(13, QCoreApplication.translate("MainWindow", u"Color Prohibit", None))
        self.toolsCombo.setItemText(14, QCoreApplication.translate("MainWindow", u"Color Average", None))

        self.toolsCombo.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select Tool & Click Add", None))
        self.toolsDelete.setText(QCoreApplication.translate("MainWindow", u"Delete", None))
        self.toolsAdd.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Add Tools", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Selected Tools", None))
        self.applicationBackPush.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.applicationNextPush.setText(QCoreApplication.translate("MainWindow", u"Next", None))
        self.testReportTabWidget.setTabText(self.testReportTabWidget.indexOf(self.applicationTab), QCoreApplication.translate("MainWindow", u"Application", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Model & Attachments Used During Application:", None))
        self.modelTypeLabel.setText(QCoreApplication.translate("MainWindow", u"Model Type:", None))
        self.attachmentCheckBox.setText(QCoreApplication.translate("MainWindow", u"Attachment:", None))
        self.attachmentComboBox.setPlaceholderText(QCoreApplication.translate("MainWindow", u"None", None))
        self.modelTypeComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"Compact Type", None))
        self.modelTypeComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"Integrated Type", None))

        self.ivGenLabel.setText(QCoreApplication.translate("MainWindow", u"IV Gen:", None))
        self.ivGenComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"IV4", None))
        self.ivGenComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"IV3", None))
        self.ivGenComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"IV2", None))

        self.modelComboBox.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Select Model...", None))
        self.modelNameLabel.setText(QCoreApplication.translate("MainWindow", u"Choose Model: *", None))
        self.polarizerCheckBox.setText(QCoreApplication.translate("MainWindow", u"Polarizer", None))
        self.polarizerComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"Sensor Head Polarizer", None))
        self.polarizerComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"External Lighting Polarizer", None))

        self.polarizerComboBox.setPlaceholderText(QCoreApplication.translate("MainWindow", u"None", None))
        self.fullPartsListLabel.setText(QCoreApplication.translate("MainWindow", u"Full Parts List", None))
        self.customizePartsListPush.setText(QCoreApplication.translate("MainWindow", u"Edit Parts List", None))
        ___qtablewidgetitem = self.partsListPreviewTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Part Number", None))
        ___qtablewidgetitem1 = self.partsListPreviewTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Description", None))
        ___qtablewidgetitem2 = self.partsListPreviewTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Qty", None))
        self.ivModelBackPush.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.ivModelNextPush.setText(QCoreApplication.translate("MainWindow", u"Next", None))
        self.testReportTabWidget.setTabText(self.testReportTabWidget.indexOf(self.modelSelectionTab), QCoreApplication.translate("MainWindow", u"IV Model && Parts", None))
        self.toSurfaceSpinBox.setSuffix(QCoreApplication.translate("MainWindow", u"mm", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Zoom:", None))
        self.zoomComboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"None", None))
        self.zoomComboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"2x", None))
        self.zoomComboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"4x", None))

        self.zoomComboBox.setPlaceholderText(QCoreApplication.translate("MainWindow", u"None", None))
        self.ivHorizontalRadio.setText(QCoreApplication.translate("MainWindow", u"Horizontal", None))
        self.bgColorLineEdit.setText("")
        self.bgColorLineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Background color / material", None))
        self.ivOrientationLabel.setText(QCoreApplication.translate("MainWindow", u"IV Orientation*    ", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Background", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Distance", None))
        self.ivVerticalRadio.setText(QCoreApplication.translate("MainWindow", u"Vertical", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Mounting:", None))
        self.mountingImageLabel.setText(QCoreApplication.translate("MainWindow", u"Mounting Image", None))
        self.mountingImageAdd.setText(QCoreApplication.translate("MainWindow", u"Select Image", None))
        self.mountingImageRemove.setText(QCoreApplication.translate("MainWindow", u"Remove Image", None))
        self.mountingImagePathLabel.setText(QCoreApplication.translate("MainWindow", u"No Image Selected", None))
        self.mountingImagePreview.setText(QCoreApplication.translate("MainWindow", u"Drag & Drop Image Here", None))
        self.mountingBackPush.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.mountingNextPush.setText(QCoreApplication.translate("MainWindow", u"Next", None))
        self.testReportTabWidget.setTabText(self.testReportTabWidget.indexOf(self.mountingTab), QCoreApplication.translate("MainWindow", u"Mounting", None))
        self.imagePanelPreviousPush.setText(QCoreApplication.translate("MainWindow", u"<", None))
        self.imageEntryTrackerLabel.setText(QCoreApplication.translate("MainWindow", u"Entry 0 of 0", None))
        self.imagePanelNextPush.setText(QCoreApplication.translate("MainWindow", u">", None))
        self.imagePanelRemovePush.setText(QCoreApplication.translate("MainWindow", u"Remove", None))
        self.imagePanelMoveUp.setText(QCoreApplication.translate("MainWindow", u"Move Up", None))
        self.imagePanelMoveDown.setText(QCoreApplication.translate("MainWindow", u"Move Down", None))
        self.imagePanelAddPush.setText(QCoreApplication.translate("MainWindow", u"Add", None))
        self.resultsBackPush.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.resultsNextPush.setText(QCoreApplication.translate("MainWindow", u"Next", None))
        self.testReportTabWidget.setTabText(self.testReportTabWidget.indexOf(self.resultsTab), QCoreApplication.translate("MainWindow", u"Results", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Final Verdict", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Limitation / Additional Information", None))
        self.limitation1Label.setText(QCoreApplication.translate("MainWindow", u"Limitation 1", None))
        self.limitation2Label.setText(QCoreApplication.translate("MainWindow", u"Limitation 2", None))
        self.limitation3Label.setText(QCoreApplication.translate("MainWindow", u"Limitation 3", None))
        self.limitation4Label.setText(QCoreApplication.translate("MainWindow", u"Limitation 4", None))
        self.limitation5Label.setText(QCoreApplication.translate("MainWindow", u"Limitation 5", None))
        self.summaryBackPush.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.previewPush.setText(QCoreApplication.translate("MainWindow", u"Preview", None))
        self.submitPush.setText(QCoreApplication.translate("MainWindow", u"Generate", None))
        self.testReportTabWidget.setTabText(self.testReportTabWidget.indexOf(self.limitationTab), QCoreApplication.translate("MainWindow", u"Summary", None))
        self.toolBar.setWindowTitle(QCoreApplication.translate("MainWindow", u"toolBar", None))
    # retranslateUi

