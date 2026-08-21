# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'image_page.ui'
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
from PySide6.QtWidgets import (QApplication, QButtonGroup, QFormLayout, QFrame,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QRadioButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from drop_label import DropLabel

class Ui_ImagePage(object):
    def setupUi(self, ImagePage):
        if not ImagePage.objectName():
            ImagePage.setObjectName(u"ImagePage")
        ImagePage.resize(629, 518)
        font = QFont()
        font.setPointSize(10)
        ImagePage.setFont(font)
        self.verticalLayout = QVBoxLayout(ImagePage)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.imagePreviewLabel = DropLabel(ImagePage)
        self.imagePreviewLabel.setObjectName(u"imagePreviewLabel")
        font1 = QFont()
        font1.setPointSize(10)
        font1.setItalic(True)
        self.imagePreviewLabel.setFont(font1)
        self.imagePreviewLabel.setAcceptDrops(True)
        self.imagePreviewLabel.setStyleSheet(u"border: 2px dashed #636363;\n"
"border-radius: 8px;")
        self.imagePreviewLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.imagePreviewLabel)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.attachImage = QPushButton(ImagePage)
        self.attachImage.setObjectName(u"attachImage")
        self.attachImage.setFont(font)

        self.horizontalLayout.addWidget(self.attachImage)

        self.removeImage = QPushButton(ImagePage)
        self.removeImage.setObjectName(u"removeImage")
        self.removeImage.setFont(font)

        self.horizontalLayout.addWidget(self.removeImage)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(-1, -1, -1, 0)
        self.label = QLabel(ImagePage)
        self.label.setObjectName(u"label")

        self.horizontalLayout_2.addWidget(self.label)

        self.okRadio = QRadioButton(ImagePage)
        self.uploadRadioGroup = QButtonGroup(ImagePage)
        self.uploadRadioGroup.setObjectName(u"uploadRadioGroup")
        self.uploadRadioGroup.addButton(self.okRadio)
        self.okRadio.setObjectName(u"okRadio")

        self.horizontalLayout_2.addWidget(self.okRadio)

        self.ngRadio = QRadioButton(ImagePage)
        self.uploadRadioGroup.addButton(self.ngRadio)
        self.ngRadio.setObjectName(u"ngRadio")

        self.horizontalLayout_2.addWidget(self.ngRadio)

        self.noRadio = QRadioButton(ImagePage)
        self.uploadRadioGroup.addButton(self.noRadio)
        self.noRadio.setObjectName(u"noRadio")
        self.noRadio.setChecked(True)

        self.horizontalLayout_2.addWidget(self.noRadio)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.line = QFrame(ImagePage)
        self.line.setObjectName(u"line")
        self.line.setFont(font)
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.titleLabel = QLabel(ImagePage)
        self.titleLabel.setObjectName(u"titleLabel")
        self.titleLabel.setFont(font)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.titleLabel)

        self.titleLineEdit = QLineEdit(ImagePage)
        self.titleLineEdit.setObjectName(u"titleLineEdit")
        self.titleLineEdit.setFont(font)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.titleLineEdit)

        self.descLabel = QLabel(ImagePage)
        self.descLabel.setObjectName(u"descLabel")
        self.descLabel.setFont(font)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.descLabel)

        self.descLineEdit = QLineEdit(ImagePage)
        self.descLineEdit.setObjectName(u"descLineEdit")
        self.descLineEdit.setFont(font)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.descLineEdit)


        self.verticalLayout.addLayout(self.formLayout)

        self.verticalLayout.setStretch(0, 1)

        self.retranslateUi(ImagePage)

        QMetaObject.connectSlotsByName(ImagePage)
    # setupUi

    def retranslateUi(self, ImagePage):
        ImagePage.setWindowTitle(QCoreApplication.translate("ImagePage", u"Form", None))
        self.imagePreviewLabel.setText(QCoreApplication.translate("ImagePage", u"Drag & Drop Image Here", None))
        self.attachImage.setText(QCoreApplication.translate("ImagePage", u"Attach Image", None))
        self.removeImage.setText(QCoreApplication.translate("ImagePage", u"Remove Image", None))
        self.label.setText(QCoreApplication.translate("ImagePage", u"Upload to Image Database as:", None))
        self.okRadio.setText(QCoreApplication.translate("ImagePage", u"OK Image", None))
        self.ngRadio.setText(QCoreApplication.translate("ImagePage", u"NG Image", None))
        self.noRadio.setText(QCoreApplication.translate("ImagePage", u"Do Not Upload", None))
        self.titleLabel.setText(QCoreApplication.translate("ImagePage", u"Title", None))
        self.descLabel.setText(QCoreApplication.translate("ImagePage", u"Desc", None))
    # retranslateUi

