    def add_storage(self, file: IO):
        """Add Storage.

        Link to documentation:
        https://support.crowdin.com/developer/api/v2/#operation/api.storages.post
        """

        return self.requester.request(method="post", path=self.get_storages_path(), file=file)
