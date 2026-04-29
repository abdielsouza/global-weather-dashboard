from scripts.dashboard import Dashboard

dashboard = Dashboard()
dashboard.prepare_all()

if __name__ == '__main__':
    dashboard.render()
else:
    app = dashboard.app # used to run directly by cli