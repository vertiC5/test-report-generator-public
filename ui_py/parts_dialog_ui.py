# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'parts_dialog.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractButton, QAbstractItemView, QApplication, QDialog,
    QDialogButtonBox, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QSpacerItem,
    QTableWidget, QTableWidgetItem, QTreeWidget, QTreeWidgetItem,
    QVBoxLayout, QWidget)

class Ui_advPartsSelectionDialog(object):
    def setupUi(self, advPartsSelectionDialog):
        if not advPartsSelectionDialog.objectName():
            advPartsSelectionDialog.setObjectName(u"advPartsSelectionDialog")
        advPartsSelectionDialog.resize(900, 600)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(advPartsSelectionDialog.sizePolicy().hasHeightForWidth())
        advPartsSelectionDialog.setSizePolicy(sizePolicy)
        advPartsSelectionDialog.setMinimumSize(QSize(900, 600))
        font = QFont()
        font.setPointSize(9)
        advPartsSelectionDialog.setFont(font)
        self.verticalLayout = QVBoxLayout(advPartsSelectionDialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(-1, -1, -1, 0)

        self.verticalLayout.addLayout(self.horizontalLayout_3)

        self.filterLineEdit = QLineEdit(advPartsSelectionDialog)
        self.filterLineEdit.setObjectName(u"filterLineEdit")

        self.verticalLayout.addWidget(self.filterLineEdit)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(-1, -1, -1, 0)
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(-1, -1, -1, 0)
        self.availableLabel = QLabel(advPartsSelectionDialog)
        self.availableLabel.setObjectName(u"availableLabel")

        self.verticalLayout_3.addWidget(self.availableLabel)

        self.treeWidget = QTreeWidget(advPartsSelectionDialog)
        self.treeWidget.setObjectName(u"treeWidget")

        self.verticalLayout_3.addWidget(self.treeWidget)


        self.horizontalLayout.addLayout(self.verticalLayout_3)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, -1, 0, -1)
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer)

        self.removePush = QPushButton(advPartsSelectionDialog)
        self.removePush.setObjectName(u"removePush")

        self.verticalLayout_4.addWidget(self.removePush)

        self.addPush = QPushButton(advPartsSelectionDialog)
        self.addPush.setObjectName(u"addPush")

        self.verticalLayout_4.addWidget(self.addPush)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)


        self.horizontalLayout.addLayout(self.verticalLayout_4)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(-1, -1, 0, -1)
        self.label_2 = QLabel(advPartsSelectionDialog)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout_5.addWidget(self.label_2)

        self.tableWidget = QTableWidget(advPartsSelectionDialog)
        if (self.tableWidget.columnCount() < 3):
            self.tableWidget.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setEditTriggers(QAbstractItemView.EditTrigger.AllEditTriggers)

        self.verticalLayout_5.addWidget(self.tableWidget)


        self.horizontalLayout.addLayout(self.verticalLayout_5)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, -1, -1, 0)
        self.numberOfPartsLabel = QLabel(advPartsSelectionDialog)
        self.numberOfPartsLabel.setObjectName(u"numberOfPartsLabel")

        self.horizontalLayout_2.addWidget(self.numberOfPartsLabel)

        self.buttonBox = QDialogButtonBox(advPartsSelectionDialog)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.horizontalLayout_2.addWidget(self.buttonBox)


        self.verticalLayout.addLayout(self.horizontalLayout_2)


        self.retranslateUi(advPartsSelectionDialog)

        QMetaObject.connectSlotsByName(advPartsSelectionDialog)
    # setupUi

    def retranslateUi(self, advPartsSelectionDialog):
        advPartsSelectionDialog.setWindowTitle(QCoreApplication.translate("advPartsSelectionDialog", u"Advanced Part Selection", None))
        self.filterLineEdit.setPlaceholderText(QCoreApplication.translate("advPartsSelectionDialog", u"Search by part number or description...", None))
        self.availableLabel.setText(QCoreApplication.translate("advPartsSelectionDialog", u"Available Parts", None))
        ___qtreewidgetitem = self.treeWidget.headerItem()
        ___qtreewidgetitem.setText(1, QCoreApplication.translate("advPartsSelectionDialog", u"Description", None))
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("advPartsSelectionDialog", u"Part Number", None))
        self.removePush.setText(QCoreApplication.translate("advPartsSelectionDialog", u"<<", None))
        self.addPush.setText(QCoreApplication.translate("advPartsSelectionDialog", u">>", None))
        self.label_2.setText(QCoreApplication.translate("advPartsSelectionDialog", u"Selected Part & Quantity", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("advPartsSelectionDialog", u"Part Number", None))
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("advPartsSelectionDialog", u"Description", None))
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("advPartsSelectionDialog", u"Qty", None))
        self.numberOfPartsLabel.setText(QCoreApplication.translate("advPartsSelectionDialog", u"Selected: 0 part(s)", None))
    # retranslateUi

