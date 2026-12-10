"""Responsive GUI; numerical calculations are delegated to the original module."""
import csv
import re
import tkinter as tk
from tkinter import ttk, font as tkfont, filedialog, messagebox
import numpy as np
from agreement_calculator import calculate_metrics

DISPLAY_SIZES=("Auto","75%","90%","100%","125%","150%","175%","200%")
BASE_WIDTH, BASE_HEIGHT=850,650
EXAMPLE="0.8\t0.1\t0.1\n0.7\t0.2\t0.1\n0.9\t0.05\t0.05"
METRICS={"agreement":"Agreement value","repeatability":"Repeatability","inter_classifier_variation":"Inter-classifier variation","total_variation":"Total variation"}

def auto_scale(width,height):
    return max(.75,min(2.,width/BASE_WIDTH,height/BASE_HEIGHT))

def parse_matrix(text,k,l):
    if k<2 or l<2:
        raise ValueError("At least two categories and two classifiers are required.")
    rows=[re.split(r"[,;\s]+",line.strip()) for line in text.splitlines() if line.strip()]
    if len(rows)!=l or any(len(row)!=k for row in rows):
        raise ValueError(f"Enter exactly {l} rows with {k} probabilities per row.")
    matrix=np.array(rows,dtype=float)
    if not np.isfinite(matrix).all() or np.any((matrix<0)|(matrix>1)):
        raise ValueError("All probabilities must be finite and between 0 and 1.")
    bad=np.flatnonzero(np.abs(matrix.sum(axis=1)-1)>=1e-6)
    if len(bad):
        raise ValueError(f"Probabilities in classifier row {bad[0]+1} must sum to 1.")
    return matrix

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Agreement Between Classifiers v1.0.3")
        self.geometry(f"{min(1400,int(self.winfo_screenwidth()*.94))}x{min(900,int(self.winfo_screenheight()*.87))}")
        self.minsize(420,320)
        self.scale=1.;self.result=None;self.display_size=tk.StringVar(value="Auto")
        self.ui_font=tkfont.Font(self,family="Segoe UI",size=-13)
        self.title_font=tkfont.Font(self,family="Segoe UI",size=-19,weight="bold")
        self.text_font=tkfont.Font(self,family="Consolas",size=-14)
        self.style=ttk.Style(self)
        self._min_width=BASE_WIDTH;self._min_height=BASE_HEIGHT
        bar=ttk.Frame(self,padding=5);bar.pack(fill="x")
        ttk.Label(bar,text="Display size").pack(side="left",padx=(0,5))
        zoom=ttk.Combobox(bar,textvariable=self.display_size,values=DISPLAY_SIZES,state="readonly",width=8)
        zoom.pack(side="left");zoom.bind("<<ComboboxSelected>>",lambda _e:self.apply_scale())
        ttk.Button(bar,text="Fit",command=self.fit_display).pack(side="left",padx=5)
        shell=ttk.Frame(self);shell.pack(fill="both",expand=True)
        shell.rowconfigure(0,weight=1);shell.columnconfigure(0,weight=1)
        self.viewport=tk.Canvas(shell,highlightthickness=0,borderwidth=0)
        sy=ttk.Scrollbar(shell,orient="vertical",command=self.viewport.yview)
        sx=ttk.Scrollbar(shell,orient="horizontal",command=self.viewport.xview)
        self.viewport.configure(xscrollcommand=sx.set,yscrollcommand=sy.set)
        self.viewport.grid(row=0,column=0,sticky="nsew");sy.grid(row=0,column=1,sticky="ns");sx.grid(row=1,column=0,sticky="ew")
        self.page=ttk.Frame(self.viewport,padding=16)
        self.content_window=self.viewport.create_window(0,0,window=self.page,anchor="nw")
        self.page.columnconfigure(0,weight=1);self.page.rowconfigure(3,weight=1)
        self.heading=ttk.Label(self.page,text="Agreement Between Classifiers",font=self.title_font)
        self.heading.grid(row=0,column=0,sticky="w",pady=(0,8))
        dimensions=ttk.Frame(self.page);dimensions.grid(row=1,column=0,sticky="w",pady=5)
        self.k=tk.StringVar(value="3");self.l=tk.StringVar(value="3")
        ttk.Label(dimensions,text="Categories (K)").pack(side="left")
        ttk.Entry(dimensions,textvariable=self.k,width=7).pack(side="left",padx=8)
        ttk.Label(dimensions,text="Classifiers (L)").pack(side="left")
        ttk.Entry(dimensions,textvariable=self.l,width=7).pack(side="left",padx=8)
        self.instructions=ttk.Label(self.page,text="One classifier per row; one probability per category. Paste from Excel or use spaces, commas or tabs. Each row must sum to 1.",justify="left",wraplength=780)
        self.instructions.grid(row=2,column=0,sticky="w",pady=5)
        editor=ttk.Frame(self.page);editor.grid(row=3,column=0,sticky="nsew")
        editor.rowconfigure(0,weight=1);editor.columnconfigure(0,weight=1)
        self.matrix=tk.Text(editor,height=9,width=45,font=self.text_font,wrap="none",undo=True)
        vy=ttk.Scrollbar(editor,orient="vertical",command=self.matrix.yview)
        hx=ttk.Scrollbar(editor,orient="horizontal",command=self.matrix.xview)
        self.matrix.configure(yscrollcommand=vy.set,xscrollcommand=hx.set)
        self.matrix.grid(row=0,column=0,sticky="nsew");vy.grid(row=0,column=1,sticky="ns");hx.grid(row=1,column=0,sticky="ew")
        self.matrix.insert("1.0",EXAMPLE)
        buttons=ttk.Frame(self.page);buttons.grid(row=4,column=0,sticky="w",pady=8)
        ttk.Button(buttons,text="Calculate",command=self.calculate).pack(side="left",padx=(0,6))
        ttk.Button(buttons,text="Load example",command=self.example).pack(side="left",padx=6)
        self.export_button=ttk.Button(buttons,text="Export CSV",command=self.export,state="disabled")
        self.export_button.pack(side="left",padx=6)
        results=ttk.LabelFrame(self.page,text="Results",padding=8);results.grid(row=5,column=0,sticky="ew")
        results.columnconfigure(1,weight=1)
        self.values={}
        for i,(key,label) in enumerate(METRICS.items()):
            ttk.Label(results,text=label).grid(row=i,column=0,sticky="w",padx=5,pady=3)
            self.values[key]=tk.StringVar(value="—")
            ttk.Label(results,textvariable=self.values[key],font=self.text_font).grid(row=i,column=1,sticky="w",padx=12)
        self.status=tk.StringVar(value="Ready. Example loaded.")
        self.status_label=ttk.Label(self.page,textvariable=self.status,wraplength=780)
        self.status_label.grid(row=6,column=0,sticky="w",pady=6)
        self.viewport.bind("<Configure>",self.viewport_changed)
        self.matrix.bind("<<Modified>>",self.edited)
        self.matrix.edit_modified(False)
        self.k.trace_add("write",self.invalidate);self.l.trace_add("write",self.invalidate)
        self.after_idle(self.fit_display)

    def invalidate(self,*_):
        self.result=None
        for v in self.values.values():v.set("—")
        self.export_button.configure(state="disabled")
        self.status.set("Input changed. Calculate to refresh results.")

    def edited(self,_event):
        if self.matrix.edit_modified():
            self.matrix.edit_modified(False);self.invalidate()

    def example(self):
        self.k.set("3");self.l.set("3")
        self.matrix.delete("1.0","end");self.matrix.insert("1.0",EXAMPLE)
        self.invalidate()

    def calculate(self):
        try:
            k,l=int(self.k.get()),int(self.l.get())
            matrix=parse_matrix(self.matrix.get("1.0","end"),k,l)
            self.matrix.edit_modified(False)
            self.result=calculate_metrics(matrix,k,l)
            for key,value in self.result.items():self.values[key].set(f"{value:.6f}")
            self.export_button.configure(state="normal")
            self.status.set(f"Calculated for {l} classifiers and {k} categories.")
        except Exception as exc:
            self.invalidate();messagebox.showerror("Invalid input",str(exc))

    def export(self):
        if self.result is None:return
        path=filedialog.asksaveasfilename(defaultextension=".csv",filetypes=[("CSV","*.csv")])
        if path:
            with open(path,"w",newline="",encoding="utf-8-sig") as f:
                writer=csv.writer(f);writer.writerow(["metric","value"]);writer.writerows(self.result.items())
            self.status.set(f"Saved: {path}")

    def fit_display(self):
        self.display_size.set("Auto");self.apply_scale()

    def apply_scale(self):
        self.update_idletasks()
        value=self.display_size.get()
        self.scale=auto_scale(self.viewport.winfo_width(),self.viewport.winfo_height()) if value=="Auto" else float(value.rstrip("%"))/100
        px=lambda v:max(1,round(v*self.scale))
        self.ui_font.configure(size=-max(10,px(13)))
        self.title_font.configure(size=-max(12,px(19)))
        self.text_font.configure(size=-max(10,px(14)))
        for name in (".","TLabel","TButton","TCombobox","TEntry","TLabelframe.Label"):
            self.style.configure(name,font=self.ui_font)
        self.style.configure("TButton",padding=(px(7),px(4)))
        self.option_add("*TCombobox*Listbox.font",self.ui_font)
        self.page.configure(padding=px(16))
        for label in (self.instructions,self.status_label):label.configure(wraplength=px(780))
        self.update_idletasks()
        self._min_width=max(px(BASE_WIDTH),self.page.winfo_reqwidth())
        self._min_height=max(px(BASE_HEIGHT),self.page.winfo_reqheight())
        self.layout_content(self.viewport.winfo_width(),self.viewport.winfo_height())
        self.viewport.xview_moveto(0);self.viewport.yview_moveto(0)

    def layout_content(self,width,height):
        width=max(width,self._min_width);height=max(height,self._min_height)
        self.viewport.itemconfigure(self.content_window,width=width,height=height)
        self.viewport.configure(scrollregion=(0,0,width,height))

    def viewport_changed(self,event):
        self.layout_content(event.width,event.height)

if __name__=="__main__":App().mainloop()
