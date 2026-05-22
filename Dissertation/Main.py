import tkinter as tk

from LoginPage import LoginPage

from AdminPages.AdminPage import AdminPage
from AdminPages.CreateQuotePage import CreateQuotePage
from AdminPages.CustomerInfo import CustomerInfo
from AdminPages.OrderAdminInbox import OrderAdminInbox
from AdminPages.OrderStatusPage import OrderStatusPage
from AdminPages.StockManagement import StockManagement

from Customerpages.CustomerPage import CustomerPage
from Customerpages.DisputePage import DisputePage
from Customerpages.OrderHistoryPage import OrderHistoryPage
from Customerpages.PersonalInfoPage import PersonalInfoPage
from Customerpages.QuoteInboxPage import QuoteInboxPage

from AuditorPages.AuditorPage import AuditorPage
from AuditorPages.AuditHistory import AuditHistory
from AuditorPages.VerificationPage import VerificationPage
from AuditorPages.BlockchainPage import BlockchainPage

from ComparisonPage import ComparisonPage

root =tk.Tk()
root.title("Login Page")

# hight width page wanted
WindowWidth = 600
WindowHight = 600
#getting the screen hight/width
ScreenHight = root.winfo_screenheight()
ScreenWidth = root.winfo_screenwidth()

#getting adjusting the w/h of window based on user screen size
x =int((ScreenWidth/2)-(WindowWidth/2))
y =int((ScreenHight/2)-(WindowHight/2))

#  create the window  and put in center 
root.geometry(F"{WindowWidth}x{WindowHight}+{x}+{y}")

Container = tk.Frame(root)
Container.pack(fill="both",expand=True)

Container.grid_rowconfigure(0,weight=1)
Container.grid_columnconfigure(0,weight=1)

def ShowPage(page):
    page.tkraise()

AdminPageFrame=None
CustomerPageFrame=None
LoginPageFrame =None

LoginPageFrame = LoginPage(Container, ShowPage, None, None, None)

AdminPageFrame = AdminPage(Container, ShowPage, LoginPageFrame)
CustomerPageFrame = CustomerPage(Container, ShowPage, LoginPageFrame)
AuditorPageFrame = AuditorPage(Container, ShowPage, LoginPageFrame)

CreateQuotePageFrame = CreateQuotePage(Container, ShowPage, AdminPageFrame)
CustomerInfoFrame = CustomerInfo(Container, ShowPage, AdminPageFrame)
OrderAdminInboxFrame = OrderAdminInbox(Container, ShowPage, AdminPageFrame)
OrderStatusPageFrame = OrderStatusPage(Container, ShowPage, AdminPageFrame)
StockManagementFrame = StockManagement(Container, ShowPage, AdminPageFrame)

QuoteInboxPageFrame = QuoteInboxPage(Container, ShowPage, CustomerPageFrame)
OrderHistoryPageFrame = OrderHistoryPage(Container, ShowPage, CustomerPageFrame)
DisputePageFrame = DisputePage(Container, ShowPage, CustomerPageFrame)
PersonalInfoPageFrame = PersonalInfoPage(Container, ShowPage, CustomerPageFrame)

AuditHistoryFrame = AuditHistory(Container, ShowPage, AuditorPageFrame)
VerificationPageFrame = VerificationPage(Container, ShowPage, AuditorPageFrame)
BlockchainPageFrame = BlockchainPage(Container, ShowPage, AuditorPageFrame)

ComparisonPageFrame = ComparisonPage(Container, ShowPage, AuditorPageFrame)

AdminPageFrame.CreateQuotePage = CreateQuotePageFrame
AdminPageFrame.CustomerInfoPage = CustomerInfoFrame
AdminPageFrame.OrderAdminInboxPage = OrderAdminInboxFrame
AdminPageFrame.OrderStatusPage = OrderStatusPageFrame
AdminPageFrame.StockManagementPage = StockManagementFrame

CustomerPageFrame.QuoteInboxPage = QuoteInboxPageFrame
CustomerPageFrame.OrderHistoryPage = OrderHistoryPageFrame
CustomerPageFrame.DisputePage = DisputePageFrame
CustomerPageFrame.PersonalInfoPage = PersonalInfoPageFrame

AuditorPageFrame.AuditHistoryPage = AuditHistoryFrame
AuditorPageFrame.VerificationPage = VerificationPageFrame
AuditorPageFrame.BlockchainPage = BlockchainPageFrame
AuditorPageFrame.ComparisonPage = ComparisonPageFrame

LoginPageFrame.AdminPage = AdminPageFrame
LoginPageFrame.CustomerPage = CustomerPageFrame
LoginPageFrame.AuditorPage = AuditorPageFrame


for page in (
    LoginPageFrame,
    AdminPageFrame,
    CustomerPageFrame,
    AuditorPageFrame,

    CreateQuotePageFrame,
    CustomerInfoFrame,
    OrderAdminInboxFrame,
    OrderStatusPageFrame,
    StockManagementFrame,

    QuoteInboxPageFrame,
    OrderHistoryPageFrame,
    DisputePageFrame,
    PersonalInfoPageFrame,

    AuditHistoryFrame,
    VerificationPageFrame,
    BlockchainPageFrame,
    ComparisonPageFrame
):
    page.grid(row=0, column=0, sticky="nsew")


ShowPage(LoginPageFrame)

root.mainloop()