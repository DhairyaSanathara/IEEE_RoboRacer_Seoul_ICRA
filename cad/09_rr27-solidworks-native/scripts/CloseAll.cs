class CloseAllX{ [System.STAThread] static void Main(){ G.Connect(); G.sw.CloseAllDocuments(true); System.Console.WriteLine("closed, open docs "+G.sw.GetDocumentCount()); } }
